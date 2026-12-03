# NEXUS-SQL-001 — The Persistent Observatory

Protocol: `nexus-sqlite-projection/1`. An opt-in, private, dependency-free
SQLite metadata projection of a **verified World Ark**. This is a local
operator tool, not a new NEXUS runtime operation or a remote gateway.

The existing Continuity/Ark verifier establishes the exact recognized object
inventory and manifest chain. Never scan the live objects directory: valid
object bytes can exist without a recognized commit. The projection reuses
WorldStore's canonical identity validation and binds its logical rows to the
Ark ref. Ark verification is integrity verification, not trust in an unknown
source or proof of truth. Use only operator-controlled, quiescent local Arks.

## Run

Create an Ark via the existing local JSONL operation, for example
`{"operation":"world.ark.create","destination":"/private/ark-001"}`
using the configured runtime and quorum. See [ARK_PROTOCOL.md](ARK_PROTOCOL.md).

Create a dedicated private directory outside any WorldStore or Ark:

```sh
mkdir -m 700 "$HOME/.nexus-index"
uv run python tools/sqlite_index.py --ark /private/ark-001 --db "$HOME/.nexus-index/001.sqlite3" rebuild
uv run python tools/sqlite_index.py --ark /private/ark-001 --db "$HOME/.nexus-index/001.sqlite3" verify
uv run python tools/sqlite_index.py --ark /private/ark-001 --db "$HOME/.nexus-index/001.sqlite3" status
uv run python tools/sqlite_index.py --ark /private/ark-001 --db "$HOME/.nexus-index/001.sqlite3" search hypothesis
uv run python tools/sqlite_index.py --ark /private/ark-001 --db "$HOME/.nexus-index/001.sqlite3" cell 'L[1,2,0]'
```

The source and database must not be changed concurrently; this is an immutable
snapshot workflow, not a live database. Rebuild publishes a new filename via
same-directory atomic no-clobber hard link after a committed SQLite transaction.
It requires a filesystem supporting hard links. If publication stops after the
link but before staging cleanup, the next inspection removes the reserved
`.nexus-index-*.tmp` staging name only if it accounts for the snapshot's sole extra link in the
private directory. Other hard links are rejected. Remove a discarded derived
snapshot explicitly or choose a new filename. Do not place the database in a
repository, public web root or canonical storage directory. POSIX owner-only
permissions are enforced; on Windows the operator must secure directory ACLs.

## Contract

- `index_manifest`: source Ark/head, generation, counts, logical projection
  identity, historical freshness and zero authority.
- `world_objects`: exact object reference and allowlisted category; unknown
  types collapse to `other`. Foreign import wrappers remain wrappers.
- `lattice_presence`: historical event, subject, profile, address and predecessor
  references. Every reserved event must satisfy the LATTICE event, subject
  binding and predecessor rules for the supported topology, or the whole
  projection fails. Historical geometry names may differ: the topology
  digest and semantics must match. Independent roots and branches are allowed.
  A row is not current occupancy; use NEXUS presence inspection for a particular lineage.
- Rebuild and inspection accept at most **10,000 recognized objects** per Ark.
  The verifier checks the manifest count before traversing object files or
  accumulating projection rows. This bounds row storage, not individual Ark
  payload sizes; Ark verification still requires memory for its inputs.
- No raw payload, prompts, credentials, votes, free text, or provenance bodies
  are copied. Metadata and hashes can still be sensitive; nothing is public.
- Search is a literal case-sensitive substring of reference/category, not SQL
  or full-text search. Address lookup is exact. Each page contains at most
  200 rows (default 50). If `has_more` is true, repeat the same lookup on
  the same snapshot with `--after` set to `next_after` (exclusive). The last
  page returns `has_more: false` and `next_after: null`, even when it is full.
- `result_order` is ascending object reference for search. `presence_history`
  is an event set in ascending **event reference**, **not chronological**
  order. Subjects and branches have no common LATTICE sequence; a limited
  page is not the earliest or latest visit to a cell.
- Every query checks exact schema, SQLite integrity and logical rows against the
  verified source. This costs a full Ark verification and is intentionally not
  a latency-optimized live service. Physical SQLite bytes are not promised
  deterministic across SQLite versions.
- Unknown schema, corruption, wrong source and unexpected rows fail closed.
  Database files are operator-owned local artifacts, not accepted uploads.
- The index is derived, not a second canonical database; deleting it does not
  delete memory. No governance, evidence, recovery or authority changes.

Future work: separately reviewed incremental/live indexing, authorized text
search, gateway and browser integration, and explicitly admitted public
snapshots. No remote endpoint, credentials, deployment, or automatic
publication is added here.
