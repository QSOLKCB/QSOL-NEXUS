#!/usr/bin/env python3
"""Operator-only SQLite projection CLI."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sqlite3
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from nexus_runtime.sqlite_index import inspect, rebuild
from nexus_runtime.world_continuity import WorldContinuityError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ark", required=True, type=Path)
    parser.add_argument("--db", required=True, type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("rebuild", "verify", "status"):
        sub.add_parser(name)
    search = sub.add_parser("search")
    search.add_argument("query")
    cell = sub.add_parser("cell")
    cell.add_argument("address")
    for command in (search, cell):
        command.add_argument("--limit", type=int, default=50)
        command.add_argument("--after", help="exclusive next_after reference from the preceding page")
    args = parser.parse_args(argv)
    try:
        if args.command == "rebuild":
            result = rebuild(args.ark, args.db)
        else:
            result = inspect(
                args.ark, args.db, query=getattr(args, "query", None),
                address=getattr(args, "address", None), limit=getattr(args, "limit", 50),
                after=getattr(args, "after", None),
            )
    except (OSError, ValueError, sqlite3.Error, WorldContinuityError) as exc:
        # Do not echo source content, SQL or private paths on failure.
        print(json.dumps({"status": "error", "error_type": type(exc).__name__}))
        return 2
    print(json.dumps(result, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
