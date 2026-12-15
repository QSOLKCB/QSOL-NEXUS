"""Check v2.2.0 source identity and local JSONL discovery. Never publish or tag."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib

from validate_readme_contract import ContractError, validate_human_coupling, validate_manifest

ROOT = Path(__file__).resolve().parents[1]
TAGS = {
    "v2.0.0": "cc6b4ffee26760e8d7c3bc88a2fcb877559e5d6a",
    "v2.1.0": "839303ea512631e527073682343341742cead975",
    "v2.1.1": "24cb0ce246d12ac99e7d190a8890ef2ddd598321",
}
BASE = "e2c48a1849e64b2c975cb47876696d9179e80b16"
PROTOCOL = "nexus/0.15"
VERSION = "2.2.0"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, timeout=30).strip()


def identity(expected: str) -> str:
    if git("rev-parse", "HEAD") != expected or git("status", "--porcelain"):
        raise ValueError("expected a clean checkout at the specified full commit")
    for tag, sha in TAGS.items():
        if git("rev-parse", f"refs/tags/{tag}^{{commit}}") != sha:
            raise ValueError(f"historical tag mismatch: {tag}")
    git("merge-base", "--is-ancestor", TAGS["v2.1.1"], BASE)
    git("merge-base", "--is-ancestor", BASE, expected)
    if git("tag", "--list", "v2.2.0") and git("rev-parse", "refs/tags/v2.2.0^{commit}") != expected:
        raise ValueError("v2.2.0 already points elsewhere")
    return git("rev-parse", "HEAD^{tree}")


def discovery() -> tuple[int, str]:
    # Use an isolated scratch world with no operator configuration or credentials.
    loader = ("import sys; sys.path.insert(0, sys.argv[1]); "
              "from nexus_runtime.__main__ import main; raise SystemExit(main(sys.argv[2:]))")
    with tempfile.TemporaryDirectory() as tmp:
        output = subprocess.check_output(
            [sys.executable, "-B", "-I", "-c", loader, str(ROOT / "src"),
             "--world", str(Path(tmp) / "world"), "--auth-root", str(Path(tmp) / "auth"),
             "--trap-root", str(Path(tmp) / "trap"),
             "--stenographer-root", str(Path(tmp) / "stenographer")],
            input='{"operation":"system.health"}\n{"operation":"system.operations"}\n',
            text=True, cwd=tmp, env={"HOME": tmp}, timeout=60,
        )
    health, listing = map(json.loads, output.splitlines())
    if (health["status"] != "ok" or listing["status"] != "ok"
            or health["runtime_version"] != VERSION or health["protocol"] != PROTOCOL):
        raise ValueError("runtime or protocol mismatch")
    operations = listing["operations"]
    data = json.dumps(operations, separators=(",", ":"), ensure_ascii=False).encode()
    return len(operations), hashlib.sha256(data).hexdigest()


def verify(expected: str) -> dict:
    tree = identity(expected)
    manifest = validate_manifest()
    validate_human_coupling(manifest)
    candidate = manifest["release_candidate_2_2_0"]
    if (candidate["previous_tag"] != "v2.1.1" or candidate["previous_commit"] != TAGS["v2.1.1"]
            or candidate["base_commit"] != BASE or candidate["target_tag"] != f"v{VERSION}"
            or candidate["protocol"] != PROTOCOL or candidate["release_authority"] is not False
            or candidate["tag_created_in_pr"] is not False):
        raise ValueError("candidate contract mismatch")
    python = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    rust = tomllib.loads((ROOT / "tui/Cargo.toml").read_text())["package"]
    lock = tomllib.loads((ROOT / "tui/Cargo.lock").read_text())["package"]
    versions = [row["version"] for row in lock if row["name"] == "nexus-irc-tui"]
    release = manifest["release_identity"]
    if (versions != [VERSION] or python["version"] != VERSION or rust["version"] != VERSION
            or release["protocol"] != PROTOCOL or release["release_posture"] != "release_candidate_2_2_0"
            or any(release[k] != VERSION for k in ("runtime", "python_package", "rust_tui"))
            or "version: " + VERSION not in (ROOT / "CITATION.cff").read_text().splitlines()):
        raise ValueError("package, citation or README mismatch")
    count, digest = discovery()
    if (count, digest) != (candidate["operations_count"], candidate["operations_sha256"]):
        raise ValueError("operation inventory changed")
    if identity(expected) != tree:
        raise ValueError("candidate changed during verification")
    return {"git_commit": expected, "git_tree": tree, "historical_tags": TAGS,
            "version": VERSION, "protocol": PROTOCOL, "operations_count": count,
            "operations_sha256": digest, "identity_verified": True, "release_authority": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect-commit", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.expect_commit), indent=2, sort_keys=True))
    except (ContractError, OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"Release verification failed: {exc}\n")
