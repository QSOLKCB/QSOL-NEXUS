"""Private, rebuildable metadata projection of a verified World Ark.

No live WorldStore writes, payload copying, network access or authority.
"""
from __future__ import annotations

from contextlib import closing
import hashlib
import os
from pathlib import Path
import sqlite3
import stat
import tempfile
from typing import Any

from .canonical import canonical_json, sha256_ref
from .world import WorldObject, WorldStore
from .world_continuity import ContinuityWorldStore
from .world_lattice import (
    WORLD_LATTICE_RESERVED_OBJECT_TYPES,
    WorldLatticeService,
)

PROTOCOL = "nexus-sqlite-projection/1"
MAX_RESULTS = 200
MAX_SOURCE_OBJECTS = 10_000
_TYPES = frozenset({
    "council_session", "evidence_snapshot", "world_relation",
    "world_hypothesis", "world_experiment", "world_imported_object",
    "world_import_receipt", "receipt", "operation_receipt",
}) | WORLD_LATTICE_RESERVED_OBJECT_TYPES

_SCHEMA = (
    "CREATE TABLE index_manifest (key TEXT PRIMARY KEY, value TEXT NOT NULL)",
    "CREATE TABLE world_objects (object_ref TEXT PRIMARY KEY, category TEXT NOT NULL)",
    "CREATE TABLE lattice_presence (event_ref TEXT PRIMARY KEY REFERENCES world_objects(object_ref), "
    "subject_ref TEXT NOT NULL REFERENCES world_objects(object_ref), "
    "profile_id TEXT NOT NULL, address TEXT NOT NULL, previous_ref TEXT REFERENCES world_objects(object_ref))",
    "CREATE INDEX world_objects_category ON world_objects(category, object_ref)",
    "CREATE INDEX lattice_presence_address ON lattice_presence(profile_id, address, event_ref)",
)

_TABLES = (
    (
        "index_manifest",
        "INSERT INTO index_manifest (key, value) VALUES (?, ?)",
        "SELECT key, value FROM index_manifest ORDER BY key",
    ),
    (
        "world_objects",
        "INSERT INTO world_objects (object_ref, category) VALUES (?, ?)",
        "SELECT object_ref, category FROM world_objects ORDER BY object_ref",
    ),
    (
        "lattice_presence",
        "INSERT INTO lattice_presence (event_ref, subject_ref, profile_id, address, previous_ref) "
        "VALUES (?, ?, ?, ?, ?)",
        "SELECT event_ref, subject_ref, profile_id, address, previous_ref "
        "FROM lattice_presence ORDER BY event_ref",
    ),
)

_STAGING_SUFFIX = ".tmp"


def _staging_prefix(target: Path) -> str:
    # Bind the reserved name to this target without embedding glob characters
    # or exceeding the filesystem's filename limit.
    return ".nexus-index-" + hashlib.sha256(os.fsencode(target.name)).hexdigest() + "-"


class _ArkObjects:
    """Read-only LATTICE subject/predecessor lookup restricted to the verified inventory."""

    def __init__(self, ark: Path, refs: list[str]) -> None:
        self.directory = ark / "objects"
        self.refs = set(refs)

    def inspect(self, ref: str) -> WorldObject:
        if ref not in self.refs:
            raise KeyError(ref)
        return WorldStore._read_validated(ref, self.directory / (ref[7:] + ".json"))


def _source(ark: Path) -> tuple[dict[str, Any], dict[str, list[tuple]]]:
    # The Ark verifier checks the entire manifest chain and exact inventory.
    # Do not scan a live objects directory or use cached WorldStore reads.
    report = ContinuityWorldStore.verify_ark(ark, max_objects=MAX_SOURCE_OBJECTS)
    manifest = ContinuityWorldStore._load_ark_manifest(ark)
    if manifest["ark_ref"] != report["ark_ref"]:
        raise ValueError("Ark changed during projection")
    refs = manifest["object_refs"]  # verify_ark requires sorted, unique references.
    source = _ArkObjects(ark, refs)
    lattice = WorldLatticeService(source)
    objects = []
    presence = []
    for ref in refs:
        obj = source.inspect(ref)
        category = obj.object_type if obj.object_type in _TYPES else "other"
        objects.append((ref, category))
        if category in WORLD_LATTICE_RESERVED_OBJECT_TYPES:
            lattice.validate_inventory_event(obj)
            p = obj.payload
            reference = p["lattice_reference"]
            presence.append((ref, p["subject_object_ref"], reference["profile_id"],
                             reference["address"], p["previous_presence_ref"]))
    if ContinuityWorldStore.verify_ark(ark, max_objects=MAX_SOURCE_OBJECTS) != report:
        raise ValueError("Ark changed during projection")
    identity = sha256_ref("sqlite-projection", {
        "protocol": PROTOCOL, "ark_ref": report["ark_ref"],
        "world_objects": objects, "lattice_presence": presence,
    })
    metadata = {
        "protocol": PROTOCOL,
        "ark_ref": report["ark_ref"],
        "recognized_head_ref": report["recognized_head_ref"],
        "generation": report["generation"],
        "object_count": len(objects),
        "presence_event_count": len(presence),
        "projection_ref": identity,
        "authority_effect": "none",
        "freshness": "historical_ark_snapshot",
    }
    return metadata, {
        "index_manifest": sorted((k, canonical_json(v)) for k, v in metadata.items()),
        "world_objects": objects,
        "lattice_presence": presence,
    }


def _reject_sidecars(path: Path) -> None:
    for suffix in ("-wal", "-shm", "-journal"):
        sidecar = Path(str(path) + suffix)
        if sidecar.exists() or sidecar.is_symlink():
            raise ValueError("SQLite sidecars are forbidden for immutable snapshots")


def _recover_staging_link(path: Path, info: os.stat_result) -> None:
    # A process can exit between link() and unlink(). Account for *both*
    # links in the private directory before removing only the staging name.
    if info.st_nlink == 2:
        for stage in path.parent.glob(f"{_staging_prefix(path)}*{_STAGING_SUFFIX}"):
            if os.path.samestat(stage.lstat(), info):
                _reject_sidecars(stage)
                stage.unlink()
                break
    if path.lstat().st_nlink != 1:
        raise ValueError("database has an unexpected hard link")


def _destination(ark: Path, database: Path, *, existing: bool) -> Path:
    path = database.absolute()
    parent = path.parent
    if parent.resolve() != parent or not parent.is_dir():
        raise ValueError("database parent must be an existing non-symlink directory")
    if os.name != "nt" and (
        parent.stat().st_uid != os.getuid() or stat.S_IMODE(parent.stat().st_mode) & 0o077
    ):
        raise ValueError("database directory must be owner-only")
    # Dedicated operator-owned directory, never inside the source Ark.
    # Also reject conventional live WorldStore directories.
    if path.is_relative_to(ark) or any(
        (p / "objects").exists() or (p / "continuity").exists()
        for p in (parent, *parent.parents)
    ):
        raise ValueError("database must be outside Ark and WorldStore directories")
    if path.suffix != ".sqlite3":
        raise ValueError("database filename must end in .sqlite3")
    if path.is_symlink():
        raise ValueError("database must not be a symbolic link")
    _reject_sidecars(path)
    if existing:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("database must be a regular snapshot file")
        if os.name != "nt" and (info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) & 0o077):
            raise ValueError("database must be owner-only")
        if info.st_nlink != 1:
            _recover_staging_link(path, info)
    elif path.exists():
        raise FileExistsError("snapshot already exists; choose a new filename")
    return path


def _schema_rows(db: sqlite3.Connection) -> list[tuple]:
    return db.execute(
        "SELECT type, name, tbl_name, sql FROM sqlite_master ORDER BY type, name"
    ).fetchall()


def _create_schema(db: sqlite3.Connection) -> None:
    db.execute("PRAGMA foreign_keys = ON")
    for statement in _SCHEMA:
        db.execute(statement)


def rebuild(ark_root: str | Path, database: str | Path) -> dict[str, Any]:
    """Build a new snapshot atomically; never overwrite an existing file."""
    ark = Path(ark_root).absolute()
    target = _destination(ark, Path(database), existing=False)
    metadata, rows = _source(ark)
    fd, temporary = tempfile.mkstemp(prefix=_staging_prefix(target), suffix=_STAGING_SUFFIX, dir=target.parent)
    os.close(fd)
    staging = Path(temporary)
    try:
        with closing(sqlite3.connect(staging)) as db:
            with db:
                _create_schema(db)
                for table, insert_sql, _ in _TABLES:
                    db.executemany(insert_sql, rows[table])
                if db.execute("PRAGMA foreign_key_check").fetchone() is not None:
                    raise ValueError("projection has invalid references")
        with staging.open("r+b") as handle:
            os.fsync(handle.fileno())
        # Same-directory hard link provides atomic no-clobber publication.
        os.link(staging, target)
    finally:
        staging.unlink(missing_ok=True)
    return {"status": "built", **metadata}


def _query_page(
    db: sqlite3.Connection, query: str | None, address: str | None, limit: int, after: str
) -> dict[str, Any]:
    if query is not None:
        key, order = "matches", "object_ref_asc"
        columns = ("object_ref", "category")
        cursor = db.execute(
            "SELECT object_ref, category FROM world_objects WHERE object_ref > ? "
            "AND (instr(object_ref, ?) > 0 OR instr(category, ?) > 0) ORDER BY object_ref LIMIT ?",
            (after, query, query, limit + 1),
        )
    else:
        key, order = "presence_history", "event_ref_asc_not_chronological"
        columns = ("event_ref", "subject_ref", "profile_id", "address", "previous_ref")
        cursor = db.execute(
            "SELECT event_ref, subject_ref, profile_id, address, previous_ref FROM lattice_presence "
            "WHERE address = ? AND event_ref > ? ORDER BY event_ref LIMIT ?",
            (address, after, limit + 1),
        )
    rows = cursor.fetchall()
    has_more = len(rows) > limit
    return {
        key: [dict(zip(columns, row)) for row in rows[:limit]],
        "result_order": order,
        "has_more": has_more,
        "next_after": rows[limit - 1][0] if has_more else None,
    }


def inspect(
    ark_root: str | Path,
    database: str | Path,
    *,
    query: str | None = None,
    address: str | None = None,
    limit: int = 50,
    after: str | None = None,
) -> dict[str, Any]:
    """Verify the exact source and all logical rows before returning results."""
    if type(limit) is not int or not 1 <= limit <= MAX_RESULTS:
        raise ValueError("limit must be between 1 and 200")
    if query is not None and (not isinstance(query, str) or not 1 <= len(query) <= 256):
        raise ValueError("query must contain 1 to 256 characters")
    if address is not None and (not isinstance(address, str) or not 1 <= len(address) <= 71):
        raise ValueError("address must contain 1 to 71 characters")
    if query is not None and address is not None:
        raise ValueError("select either metadata search or address history")
    if after is not None:
        if query is None and address is None:
            raise ValueError("after requires a search or address lookup")
        WorldStore._validate_object_ref(after)
    ark = Path(ark_root).absolute()
    target = _destination(ark, Path(database), existing=True)
    metadata, rows = _source(ark)
    # Local, owner-controlled immutable snapshot only; never accept uploaded DBs.
    with closing(sqlite3.connect(target.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        db.execute("PRAGMA trusted_schema = OFF")
        db.execute("PRAGMA query_only = ON")
        with closing(sqlite3.connect(":memory:")) as expected:
            _create_schema(expected)
            if _schema_rows(db) != _schema_rows(expected):
                raise ValueError("unexpected SQLite schema")
        if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise ValueError("SQLite integrity check failed")
        for table, _, select_sql in _TABLES:
            actual = db.execute(select_sql)
            for row in rows[table]:
                if actual.fetchone() != row:
                    raise ValueError("SQLite projection differs from verified Ark")
            if actual.fetchone() is not None:
                raise ValueError("SQLite projection contains extra rows")
        result = {"status": "verified", **metadata}
        if query is not None or address is not None:
            result.update(_query_page(db, query, address, limit, after or ""))
    return result
