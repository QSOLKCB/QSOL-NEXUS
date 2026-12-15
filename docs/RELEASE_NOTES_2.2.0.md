# QSOL-NEXUS v2.2.0 — The Persistent Observatory

You can now explore QSOL from a browser and search a saved world from your own machine. The two views have different sources. The public observatory shows curated material. The private SQLite index reads a verified World Ark and keeps the original history intact.

## Search a saved world

Build an index in a new private directory outside the Ark and the live WorldStore. Use a local Ark you control and leave it unchanged during indexing.

```sh
mkdir -m 700 "$HOME/.nexus-index"
ark=/path/to/verified-ark
db="$HOME/.nexus-index/world-001.sqlite3"
python3 -B tools/sqlite_index.py --ark "$ark" --db "$db" rebuild
python3 -B tools/sqlite_index.py --ark "$ark" --db "$db" verify
python3 -B tools/sqlite_index.py --ark "$ark" --db "$db" search hypothesis
python3 -B tools/sqlite_index.py --ark "$ark" --db "$db" cell 'L[1,2,0]'
```

- Search up to 10,000 recognized objects per Ark by reference or category. Each query verifies the source and checks the derived rows.
- Explore historical LATTICE presence by address. Events appear in reference order. Their position in a page says nothing about when they occurred or who occupies the cell today.
- Read 50 results per page by default, up to 200. When `has_more` is true, repeat the same query with `--after` and the returned `next_after` value.
- Keep the database private. It contains metadata and references without raw payload text, prompts or votes. Keep the source Ark for recovery. The index can be rebuilt at a fresh path.

[SQLite operator guide](https://github.com/QSOLKCB/QSOL-NEXUS/blob/v2.2.0/docs/SQLITE_PROJECTION.md)

## Explore QSOL in a browser

The [public observatory](https://qsolkcb.github.io/QSOL-NEXUS/) maps eight QSOL systems, links their source repositories and includes an interactive LATTICE explorer. The [research dashboard](https://qsolkcb.github.io/QSOL-NEXUS/research.html) displays a static export. Its optional Notion exporter requires both public visibility and explicit publication approval.

The observatory links to the separately authenticated [CONTROL gateway](https://qsol-control-edge.onrender.com/). GitHub Pages handles no operator credentials and makes no runtime calls. Hosted Supabase workspaces, meeting-room messages and PostgreSQL Ark preservation belong to [QSOL-CONTROL v2.7.0](https://github.com/QSOLKCB/QSOL-CONTROL/releases/tag/v2.7.0).

## Compatibility and provenance

The Python runtime, package and Rust TUI advance to 2.2.0. The JSONL protocol stays at `nexus/0.15` with the same 177 operation names as v2.1.1. The SQLite tool runs separately and requires no WorldStore migration. No new hosted Council execution or live federation is enabled. Indexing and publication confer no evidence or voting authority.

The comparison begins at the published [v2.1.1 tag](https://github.com/QSOLKCB/QSOL-NEXUS/tree/v2.1.1), which includes changes through PR #64.

## Merged work

- [#65](https://github.com/QSOLKCB/QSOL-NEXUS/pull/65) — Public observatory, eight-system map and LATTICE explorer
- [#66](https://github.com/QSOLKCB/QSOL-NEXUS/pull/66) — Separate authenticated gateway entry point
- [#67](https://github.com/QSOLKCB/QSOL-NEXUS/pull/67) — Research export and static dashboard
- [#68](https://github.com/QSOLKCB/QSOL-NEXUS/pull/68) — NEXUS-SQL-001, the private SQLite observatory

[Full changelog from v2.1.1 to v2.2.0](https://github.com/QSOLKCB/QSOL-NEXUS/compare/v2.1.1...v2.2.0)
