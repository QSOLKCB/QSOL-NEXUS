from __future__ import annotations

from contextlib import closing
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

from nexus_runtime.sqlite_index import inspect, rebuild
from nexus_runtime.world import WorldStore
from nexus_runtime.world_continuity import ContinuityWorldStore, WorldContinuityError
from nexus_runtime.world_lattice import LATTICE_PROFILE_ID


class SQLiteProjectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.world = ContinuityWorldStore(self.root / "world")
        self.subject = self.world.create_object("world_hypothesis", {"statement": "PRIVATE TEXT"})
        self.wrapper = self.world.create_object(
            "world_imported_object", {"source": {"object_type": "council_session", "secret": "PRIVATE TEXT"}}
        )
        self.event = self.world.create_object("world_presence_placement", {
            "schema_version": "nexus-world-presence/1",
            "authority_effect": "none",
            "subject_object_ref": self.subject.object_id,
            "previous_presence_ref": None,
            "lattice_reference": {
                "protocol": "qsol-lattice-reference/1",
                "profile_id": LATTICE_PROFILE_ID,
                "address": "L[1,2,0]",
                "authority": "storage-only",
            },
        })
        # Valid bytes in the primary directory are not necessarily committed history.
        self.orphan = WorldStore(self.root / "world").create_object("council_session", {})
        self.ark = self.root / "ark"
        self.world.create_ark(self.ark)
        self.output = self.root / "index"
        self.output.mkdir(mode=0o700)
        self.db = self.output / "observatory.sqlite3"

    def test_reconstruction_and_quarantine(self):
        first = rebuild(self.ark, self.db)
        other = self.output / "again.sqlite3"
        second = rebuild(self.ark, other)
        self.assertEqual(first, second)
        self.assertEqual(first["object_count"], 3)
        self.assertEqual(inspect(self.ark, self.db)["projection_ref"], first["projection_ref"])
        self.assertEqual(inspect(self.ark, self.db, query="council_session")["matches"], [])
        self.assertEqual(inspect(self.ark, self.db, query=self.orphan.object_id)["matches"], [])
        self.assertEqual(inspect(self.ark, self.db, query="world_imported_object")["matches"], [
            {"object_ref": self.wrapper.object_id, "category": "world_imported_object"}
        ])
        self.assertEqual(inspect(self.ark, self.db, query="hypothesis")["matches"], [
            {"object_ref": self.subject.object_id, "category": "world_hypothesis"}
        ])
        self.assertNotIn(b"PRIVATE TEXT", self.db.read_bytes())
        self.assertEqual(inspect(self.ark, self.db, address="L[1,2,0]")["presence_history"][0]["event_ref"],
                         self.event.object_id)
        if os.name != "nt":
            self.assertEqual(self.db.stat().st_mode & 0o077, 0)

    def test_no_clobber_and_source_unchanged(self):
        before = {p: p.read_bytes() for p in self.ark.rglob("*") if p.is_file()}
        rebuild(self.ark, self.db)
        original = self.db.read_bytes()
        with self.assertRaises(FileExistsError):
            rebuild(self.ark, self.db)
        self.assertEqual(self.db.read_bytes(), original)
        inspect(self.ark, self.db)
        self.assertEqual(before, {p: p.read_bytes() for p in self.ark.rglob("*") if p.is_file()})
        with self.assertRaises(ValueError):
            rebuild(self.ark, self.ark / "bad.sqlite3")
        with self.assertRaises(ValueError):
            rebuild(self.ark, self.root / "world" / "bad.sqlite3")

    def test_tamper_and_injection(self):
        rebuild(self.ark, self.db)
        self.assertEqual(inspect(self.ark, self.db, query="' OR 1=1 --")["matches"], [])
        with self.assertRaises(ValueError):
            inspect(self.ark, self.db, limit=201)
        with closing(sqlite3.connect(self.db)) as db:
            with db:
                db.execute("UPDATE world_objects SET category = 'council_session' WHERE object_ref = ?",
                           (self.wrapper.object_id,))
        with self.assertRaises(ValueError):
            inspect(self.ark, self.db)
        with closing(sqlite3.connect(self.db)) as db:
            with db:
                db.execute("CREATE TABLE surprise (value TEXT)")
        with self.assertRaises(ValueError):
            inspect(self.ark, self.db)

    def test_source_corruption_and_snapshot_mismatch(self):
        rebuild(self.ark, self.db)
        self.world.create_object("world_experiment", {})
        new_ark = self.root / "new-ark"
        self.world.create_ark(new_ark)
        with self.assertRaises(ValueError):
            inspect(new_ark, self.db)
        path = self.ark / "objects" / (self.subject.object_id[7:] + ".json")
        path.write_bytes(b"{}\n")
        with self.assertRaises(WorldContinuityError):
            inspect(self.ark, self.db)
        missing = self.output / "failed.sqlite3"
        with self.assertRaises(WorldContinuityError):
            rebuild(self.ark, missing)
        self.assertFalse(missing.exists())

    @unittest.skipIf(os.name == "nt", "POSIX file policy")
    def test_symlink_sidecar_and_permissions(self):
        rebuild(self.ark, self.db)
        alias = self.output / "alias.sqlite3"
        alias.symlink_to(self.db)
        with self.assertRaises(ValueError):
            inspect(self.ark, alias)
        sidecar = Path(str(self.db) + "-wal")
        sidecar.touch()
        with self.assertRaises(ValueError):
            inspect(self.ark, self.db)
        sidecar.unlink()
        self.db.chmod(0o644)
        with self.assertRaises(ValueError):
            inspect(self.ark, self.db)


if __name__ == "__main__":
    unittest.main()
