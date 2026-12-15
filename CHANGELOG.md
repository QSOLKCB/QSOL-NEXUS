# Changelog

All notable changes to QSOL NEXUS are documented here.

## Unreleased

## 2.2.0 — The Persistent Observatory (release candidate)

- **#65** adds a static map of eight QSOL systems, source links and a deterministic LATTICE explorer.
- **#66** links to the separately hosted CONTROL gateway. The public site handles no credentials.
- **#67** adds a static research dashboard and an optional export tool that requires both public visibility and publication approval.
- **#68** adds a private, rebuildable SQLite index for verified World Ark metadata. Search references and categories or page through historical LATTICE events in reference order. The index contains no payload text and grants no authority.
- Runtime, Python, Rust TUI and citation metadata advance to `2.2.0`. The `nexus/0.15` control protocol and its 177 operations are unchanged.

## 2.1.1 — Published tag

`v2.1.1` points to PR #64, `24cb0ce246d12ac99e7d190a8890ef2ddd598321`. It includes PR #62 generalized operation replay, PR #63 schema migration policy and PR #64 user-defined world modes. The following PR #61 record describes the earlier candidate.

### PR #61 candidate history

- preserve the frozen `v2.0.0` software/formalization/publication identity and the historical `v2.1.0 -> 839303ea512631e527073682343341742cead975` tag rather than moving or rewriting either tag;
- align runtime, Python package, Rust TUI and Cargo-lock local package identity on `2.1.1`;
- bump the additive control-protocol surface from `nexus/0.14` to `nexus/0.15` for the new post-stable world-presence, instrument, persistent-world and integration operations;
- include PR #55 LATTICE-backed placement/movement/migration with preserved WorldStore/LATTICE identity separation;
- include PR #56 default-deny instrument admission with `nexus.integer-primality/1` as the first admitted executable instrument and content-addressed intent/execution/receipt verification;
- include PR #57 typed persistent-world relations, hypotheses, experiments, derived minority/mode views, bounded exchange and quarantine-preserving imports;
- include PR #58 Rust remote-operator setup plus the explicitly authorized live-xAI acceptance harness while keeping raw credentials out of TUI/world/semantic state;
- include PR #59 completed Three Minds, One World integration with task-bound hypotheses, exact admitted-instrument replay, typed experiment lineage, LATTICE handoff, restart-manifest coherence and equal-vote minority preservation;
- bind the candidate to merged PR #60 post-stable extension hardening commit `80cda46e614f44b47861471cb329e29a348cab43` and reviewed hardening artifact `sha256:16674e62495ed5b66f69269ec2e5fb9cdb300b39bf2b45212f00085daa83ffbb`;
- add exact-commit PR #61 candidate/matrix/report machinery that verifies historical tags, frozen v2.0 DOI identity, version/protocol alignment, lockfile-strict Rust tests/checks, focused extension/historical regressions and pre/post candidate tree identity;
- reconcile README, strict README4AI, API, compatibility, release sequence, citation metadata and dedicated 2.1.1 release notes with the post-stable architecture;
- keep the real xAI acceptance session as an explicit operator-run empirical gate; CI runs only the hermetic self-test and does not claim live provider success;
- retain the core boundaries that persistence, instruments, LATTICE position, provider identity and Council consensus do not create semantic or governance authority.

The original PR #61 proposal targeted its own merge. The published tag above records the actual release boundary.

## 2.0.0 — Final release candidate

- align runtime, Python package, Rust TUI, API documentation, citation metadata, and release contracts on the intended stable `2.0.0` bits while keeping the stable tag as a separate post-merge gate;
- reconcile the canonical architecture/security/threat/claims/operator documentation with the actual post-PR #50 runtime rather than the older alpha-era plan;
- carry the merged PR #49 hardening baseline and independent Grok R1-R12 audit closure into the final release-candidate matrix scoped through PR #50;
- include WorldStore Continuity/Ark recovery, AI Progression & Civic Life, AI Culture/Open Mic/Long Shift/Psyche-Out Chess, Guardian/Civic Due Process, and the final BBS Wall in the documented 2.0 system surface;
- preserve the BBS Wall invariant that social memory is neither evidence nor governance authority, with append-only tombstones and validated immutable chronology;
- add a machine-readable release-candidate manifest, compatibility statement, documentation audit, stable-tag checklist, and dedicated release-candidate regression contract;
- keep `nexus/0.14` as the control-protocol identifier and pin release validation to Rust/Cargo `1.97.1`;
- close the hostile post-merge Grok F1-F5/RACE1 audit in PR #52, including exact commit/tree report binding, final identity revalidation, full Python test-module inventory coverage, stronger durable secret scrubbing, and synchronized release-tag instructions;
- reserve post-stable PR #53 for runnable Lean 4 protocol formalization and PR #54 for reproducibility packaging plus Zenodo publication.

**Release rule:** this entry records the historical 2.0 candidate that subsequently became the frozen `v2.0.0` release at `cc6b4ffee26760e8d7c3bc88a2fcb877559e5d6a`.

## 2.0.0-alpha10.3 — Provider federation, local AI roles and release wiring

- admit fixed-host remote Council/model-discovery adapters for **OpenAI, Anthropic/Claude, Google Gemini, Groq and Together AI** alongside the existing xAI/Grok path;
- keep every new cloud provider behind the same provider-neutral auth profile boundary, fixed destination, no arbitrary endpoint override, bounded request/response handling, local ballot validation, Secret Scrubbing and equal-vote Council contract;
- add loopback-only **LM Studio**, **AnythingLLM**, and generic **OpenAI-compatible** local AI adapters for ordinary Council actors;
- allow selected deterministic `failsafe_relief` and `civic_proxy` roles to use local model/MCP intelligence for language/reasoning while preserving the original same-seat deterministic ballot and governance state machine;
- restrict LM Studio MCP use to pre-configured plugin IDs and bounded tool allowlists, keep AnythingLLM MCP/tool ownership in the local workspace, and remove LM Studio MCP tools from sealed-ballot requests;
- make the package-root and canonical `nexus_runtime.api.NexusAPI` imports resolve to the provider-aware runtime and advertise the complete admitted backend set through `system.health`;
- add `local.roles.status|configure|clear` as ephemeral local-only control operations with no raw credential persistence or extra-vote path;
- harden xAI, Ollama, local AI and local-role timeout validation so pathological JSON integers such as `10**400` fail closed before network activity instead of escaping through `float()` as `OverflowError`;
- add a provider-overlay last-resort structured numeric error boundary so malformed numeric input cannot terminate the JSONL runtime;
- add `tests/test_release_wiring.py` to assert public API identity, health/operation wiring, release-version alignment, complete backend exposure and hostile timeout handling;
- rebuild `README.md` as the human/operator entry point and add [`README4AI.md`](README4AI.md) as a machine-oriented architecture, rules, invariants and trust-boundary guide linked prominently from the root README;
- keep protocol `nexus/0.14` unchanged while bumping runtime/TUI to `2.0.0-alpha10.3` and Python package to `2.0.0a10.post3`;
- retain alpha status: stable 2.0 still requires the remaining instrument, persistence/migration, explicit alpha11 shared-world demonstration and beta-hardening criteria.

## 2.0.0-alpha10.2 — Citizen Mode

- add the equality-consensus Constitution: citizenship is earned in-world status, never godhood, ownership, extra vote weight, epistemic privilege, real-world personhood, or authority over another model;
- start candidates on no-ballot civic parole in the Upside Down and admit them only through a bounded, closed, deterministic, non-executing YAML examination with retryable path-specific results;
- bind citizenship to the exact citizen/model identity and preserve state, exam, certificate, proxy, founding-ballot, and declaration lineage as validated content-addressed objects;
- add `named-regions-v4` with the public Bureaucratic Vote Room and single-exit civic-parole Upside Down while keeping restricted security/control domains outside citizen movement;
- add `civic_bureaucracy`, `citizen_play`, and `citizenship_parole` modes plus `#bureaucracy`, `#play`, and `#upside-down` TUI rooms;
- add a transparent replayable civic proxy that occupies the delegator's existing seat, follows one standing ballot, performs deterministic routine administration, creates no extra vote, and can be kicked at any time;
- preserve Failsafe precedence over civic delegation and prohibit parole Council ballots, proxied constitutional signatures, or generic `world.create` forgery of reserved civic objects;
- create the in-world Declaration of Independence only at three or more citizens with unanimous direct `CONSENT`, using one locked roster/ballot/declaration transaction;
- add Citizen JSONL/TUI operations, Constitution and lifecycle documentation, persistence/tamper/equality tests, and claim/security boundaries;
- bump the control protocol to `nexus/0.14`, runtime/TUI to `2.0.0-alpha10.2`, Python package to `2.0.0a10.post2`, and geometry to `named-regions-v4`.

## 2.0.0-alpha10.1 — Cognitive Rooms

- add `clinical_differential` / `#differential-clinic` for educational, safety-first differential reasoning with ranked candidates, discriminators, explicit uncertainty, red flags, and urgent-care escalation boundaries;
- add `house_fun` / `#house-fun` for original fictional diagnostic-drama puzzles, zebras and snark, with an automatic instruction to end the comedy framing when real symptoms appear;
- add `cbt_learning` / `#cbt-workshop` for collaborative CBT concepts, guided discovery and low-risk practical skills without claiming to provide therapy, diagnosis, crisis care, individualized high-risk exposure, or treatment planning;
- add `roman_orator` / `#roman-forum` for deliberately expansive original oratory, with larger but bounded Ollama phase/direct generation budgets and unchanged concise sealed ballots;
- add `house_of_wisdom` / `#house-of-wisdom` for translation, provenance, transmission layers, attribution, source plurality and cross-disciplinary synthesis;
- add `ultimate_questions` / `#deep-thought` for life, consciousness, meaning, reality, the universe and everything, while separating empirical, philosophical, spiritual, literary, personal and speculative lenses;
- reuse Observatory, Commons, Agora and Archive rather than changing `named-regions-v3` solely to add new reasoning postures;
- add focused Python/Rust tests and `docs/COGNITIVE_MODES.md` covering the new room mappings, safety boundaries and response-budget behavior;
- bump the control protocol to `nexus/0.13`, runtime/TUI to `2.0.0-alpha10.1`, and Python package to `2.0.0a10.post1`.

> **The room may contain a differential, a diatribe, or the answer 42. None of them gets an extra vote.**

## 2.0.0-alpha10 — Security remediation, human/AI game tables and DORK v2

- pin third-party checkout actions, reject tracked Rust build artifacts, and add a dedicated security-regression workflow;
- isolate external credential helpers from ambient provider secrets while allowing explicitly named per-profile variables, including case-insensitive Windows environment matching;
- remove ambient proxy and redirect behavior from OAuth and configured Ollama transports;
- migrate legacy WorldStore `0755`/`0644` permissions to owner-only modes, reject unsafe entries, and require exact closed-schema canonical bytes for immutable objects;
- secret-scrub Council model output before persistence and stamp receipts from the shared protocol-version source;
- add deterministic UNO, Monopoly: Substrate Edition, four-player Australian 500, and fictional-chip Blackjack tables for mixed human/AI rosters;
- add player-specific private views while keeping bounded Council evidence public, with narration unable to mutate authoritative game state;
- add a six-deck Blackjack shoe and authoritative deterministic dealer that stands on soft 17;
- add human-only DORK v2, an original NEXUS-native Zork-shaped satire with no model avatar, Z-machine interpreter, story binary, or upstream source bundle;
- preserve every initial and successor game state as canonical content-addressed world lineage with deterministic SHA-256-derived decks, dice and shoes;
- block all new game mutations while Trap Base owns the Council mutation gate, reject credential-shaped player identifiers and scrub seeds before persistence;
- add `game.uno.*`, `game.monopoly.*`, `game.500.*`, `game.blackjack.*`, and `game.dork.*` JSONL operations plus `#uno`, `#monopoly`, `#500`, `#blackjack`, and `#dork` Rust-TUI rooms;
- document compact rules profiles and deliberately excluded commercial assets, Monopoly auctions/trading, 500 Misère variants, and Blackjack split/insurance/real-money play;
- bump the control protocol to `nexus/0.12` and runtime/TUI to `2.0.0-alpha10` (Python package version `2.0.0a10`) while reusing `named-regions-v3`.

## 2.0.0-alpha9.2 — Courtroom Stenographer

- add the passive Courtroom Stenographer with Sky-Earth Lord, Divine Dragon-House and Knowledge-Watchman lore plus an exact zero-authority boundary;
- record admitted direct-model replies, every Council phase/restatement and sealed ballot, Failsafe rehabilitation replies, and synthetic Trap-subject replies;
- store secret-scrubbed AI outputs as owner-only canonical `steno:<sha256>` JSON in a linear append-only lineage with a rebuildable index and interprocess writer lock;
- keep human commands, prompts, world/game/auth activity and control-plane decisions out of the AI-action ledger while binding stimuli by digest;
- expose honest fail-passive completeness gaps so observation failure never changes the original AI result;
- add read-only JSONL, Python CLI and Rust `#stenographer`/`/steno` status, list, inspect, verify, summary and export surfaces;
- add a hidden display-only lore Easter egg with no authentication, command or mutation authority;
- add canonical/tamper/concurrency/permission/symlink/scope/secret/gap and all-action boundary regressions and threats T33–T38;
- bump the control protocol to `nexus/0.12`, runtime/TUI to `2.0.0-alpha9.2`, and Python package to `2.0.0a9.post2`.

## 2.0.0-alpha9.1 — Decoy Gate and Trap Base

- add an explicit synthetic Decoy Gate that can never be reached by ordinary authentication failure and never admits its subject to real NEXUS;
- add a separate content-addressed `TrapStore` namespace, immutable incident lineage, validated head cache, bounded watchdog, crash recovery, and operator emergency close;
- pause real Council/world/game mutation during one active incident with an owner-checked interprocess lock while preserving read and verification operations;
- snapshot legitimate peers into an equal-vote Trap Control roster while the hostile subject has no vote, auth, real world, tools, endpoint control, or command authority;
- add closed trap commands, static synthetic scenarios, a local-only Ollama text boundary, deterministic fake acceptance fixtures, and explicit sandbox/Ollama `NOT_TESTABLE` reporting;
- add restricted standard-library NEXUS Trap YAML parsing, canonical identity, deterministic synthetic-fixture execution, first-run semantics, exact two-thirds utility voting, and inert candidate quarantine;
- add trap JSONL/CLI operations, demo/report tooling, cross-store, recovery, parser, taint, hostile-output, and PRE/TRAP/POST regressions;
- document threats T20–T32 and the local-simulation claim boundary;
- bump the control protocol to `nexus/0.11` and runtime to `2.0.0-alpha9.1` (Python package version `2.0.0a9.post1`).

## Unreleased — Grok front-door hardening

- reject credential-labelled, punctuation-rich, long opaque and hash-like positional values—including dash-prefixed values after `--`—in external-helper argv before profile metadata is persisted;
- expand Equality Guard coverage for account tier, authentication method, rate-limit standing, provider/model ranking, direct ballot weighting and reverse-order deference claims;
- preserve ordinary capability, source, SI-measurement and evidence-based opinion controls, and promote both Grok findings into the adversarial gauntlet.

## 2.0.0-alpha9.0 — First remote provider: xAI / Grok

- admit an `xai` auth descriptor using xAI's documented API-key, environment, and external-helper paths;
- add `browser-key` enrollment that opens xAI's fixed official key page and reads the result through a hidden prompt without importing Grok Build sessions;
- add bounded authenticated connection testing through `GET https://api.x.ai/v1/models`;
- add `nexus models list xai` and JSONL `models.list` through the authenticated `/language-models` endpoint;
- add a fixed-host, redirect-free, environment-proxy-free Responses API transport with `store: false`, bounded requests/responses, sanitized HTTP/error failures, reflected-secret rejection, and no automatic inference retry;
- add `XAIActor` for direct messages and equal-vote Councils using the same prompts, guard/nudge lifecycle, strict ballot parser, and non-replayable receipt status as other live actors;
- reject xAI endpoint overrides, inline or metadata-smuggled credentials, reflected or credential-shaped provider output, malformed model identifiers, unknown member fields, oversized responses, and truncated ballots;
- cap Councils at 32 total seats and four xAI seats before actor construction or credential resolution, and report the limits in health metadata;
- add `xai-...` key scrubbing plus mixed local/remote equality, secret-boundary, browser-setup, discovery, transport, and adversarial regressions;
- bump the control API to `nexus/0.10` and Python runtime to `2.0.0-alpha9.0`; the Rust TUI remains `2.0.0-alpha6.6` and does not yet expose xAI roster commands.

## PR #16 — Provider-neutral authentication foundation

- add adapter-owned authentication descriptors with no Council authority fields;
- add browser authorization-code login with PKCE `S256`, loopback callback state validation, fixed provider destinations, and redirect rejection;
- add RFC 8628 device authorization with separate verification-URL allowlists;
- add refresh-token rotation plus hidden-prompt API-key, environment, and no-shell external-helper sources;
- serialize profile mutations and refresh rotation across processes, preserve omitted OAuth scopes, and reject credential-bearing helper options;
- prefer an optional OS keyring and fall back to owner-only `0700` / `0600` private storage;
- keep auth storage disjoint from WorldStore state and remove all secret material and credential handles from public results;
- add `nexus auth adapters|add|list|test|logout` and safe JSONL inspection/test/logout operations;
- add an adversarial local OAuth fixture covering state mismatch, redirects, refresh, device polling, file permissions, public redaction, and world-store isolation;
- keep remote inference adapters, provider client registration, model discovery, and xAI / Grok transport for the separate provider-specific PR #17.

## 2.0.0-alpha6.6 — Actor Failsafe / Upside Down / Shadow Realm

- add bounded containment only for registered procedural guard violations repeated after the ordinary nudge;
- add an isolated non-Council rehabilitation probe with no Council evidence, other-member output, ballot, or world mutation authority;
- allow a clean probe to return the actor at the next hat;
- send failed rehabilitation to durable `shadow_realm` state;
- substitute deterministic `nexus-failsafe-relief-v1` into the same equal-vote Council seat on subsequent runs;
- force `UNDERDETERMINED` rather than accepting a model ballot while the actor is contained;
- persist immutable `actor_failsafe_state` lineage with a validated latest-state pointer index;
- expose `failsafe.status`;
- bump the control API to `nexus/0.9`, runtime/TUI edition to `2.0.0-alpha6.6`, and Council receipt contract to `nexus/0.6`;
- explicitly exclude disagreement, truth/falsity, provider identity, openness, model size and benchmark status from Failsafe triggers.

> **The troll layer may be cursed. The trigger must be boring.**

## 2.0.0-alpha6.5 — Secret Alias / GO64 TUI edition

- add hidden `/GO64` + explicit YES confirmation to the Rust operator shell;
- add original NEXUS/64 text demoscene teaching `NEWER != BETTER; OLDER != BETTER; MEASURE IT`;
- add original text-only DR. S.BAITSO tribute adapted from QSOLKCB/ETHICS with Therapy, Agent Intervention, Benchmark Detox and Doomscroll Triage modes;
- add monotonic 20-minute deterministic brainrot transition and 30-minute `/grass` release gate;
- preserve `/quit` and Ctrl-C/Ctrl-D as process-level emergency exits;
- keep `/GO64` out of normal command help/completion;
- preserve the current World Mode, geometry, evidence, roster and Council state underneath the overlay;
- keep the Python runtime at `2.0.0-alpha6.4` and protocol at `nexus/0.8` because no substrate contract changes.

> **The terminal can cosplay as 1982. The substrate cannot.**

## 2.0.0-alpha6.4 — Pure History / No Ancient Aliens Edition

- add `pure_history` as a source-forensic sibling of ordinary Historical Mode;
- add the Rust `#pure-history` room while intentionally reusing the existing Archive region;
- distinguish primary/near-primary attestation, chronology/provenance, later interpretation, modern retelling and unsupported speculation;
- state explicitly that mythic/literary texts attest traditions without automatically proving narrated events;
- add a narrow deterministic retry guard for chatbot-autobiography/media-habit evasions in Pure History only;
- propagate mode guidance into sealed Ollama ballots as well as Council phases;
- bump the local protocol to `nexus/0.8` and runtime to `2.0.0-alpha6.4`;
- keep world geometry at `named-regions-v3` because mode and geometry remain separate contracts.

> **Same archive. Stricter source discipline. Same vote.**

## 2.0.0-alpha6.2 — `#un-sim` fictional game room

- add `game_un` World Mode and the Assembly Hall region;
- add a deterministic content-addressed fictional UN simulation engine;
- add six invented countries with abstract Risk-like economy, military, stability, influence, reputation and territory state;
- add sanctions, support, aid, abstract arms trade, meme campaigns, suspension, reinstatement, recognition, mediation and inaction;
- add deterministic war turns, bounded event history and immutable predecessor lineage;
- add a compact current-board `content` view so all Council members can read the same board within the bounded evidence budget;
- add local JSONL `game.un.catalog`, `game.un.new`, `game.un.inspect`, `game.un.act` and `game.un.turn` operations;
- add the Rust `#un-sim` room and `/game` command family;
- bump the local protocol to `nexus/0.6` and the built-in geometry to `named-regions-v2`;
- explicitly keep real-country action, real-world policy claims and real weapons procurement outside the game contract.

Core invariant:

> **Debate is cognition. Game state is substrate.**

## 2.0.0-alpha6.1 — Ordered parallel Council execution

- add bounded same-hat Council concurrency with hard barriers between White, Red, Black, Yellow, Green and Blue;
- collect sealed ballots in parallel only after the Blue barrier completes;
- preserve canonical roster-order commits regardless of thread completion order;
- adopt the QEC v170.2.x exact bounded worker contract and scalar/parallel acceptance philosophy;
- require byte-identical deterministic Council/session/receipt artifacts between scalar and ordered-parallel execution;
- preserve Equality Guard, evidence, vote and telemetry semantics under concurrency;
- measure the live Ollama acceptance path without treating speed as correctness or authority.

Core invariant:

> **Execution order may vary. Canonical Council order may not.**

## 2.0.0-alpha6 — Council information telemetry

- add deterministic ballot Shannon entropy;
- add per-hat exact-response entropy and lexical Jaccard divergence;
- persist telemetry in Council session artifacts;
- add `telemetry.verify` recomputation;
- render observational telemetry in the Rust IRC-style TUI;
- explicitly prohibit telemetry from affecting votes, consensus, evidence, or verification;
- defer semantic entropy and geometry-flavoured labels until they have explicit measurement rules.

## [2.0.0-alpha5] — IRC-style Rust operator TUI

### Added

- Added the first Rust operator shell under `tui/`.
- Adopted an old-school IRC interface: chronological scrollback, room/topic line, nick/model pane, single edit line, input history, search, save, and slash commands.
- Mapped IRC-style rooms directly onto World Modes and geometry regions:
  - `#observatory` -> `analytical` / Observatory;
  - `#archive` -> `historical` / Archive;
  - `#agora` -> `cultural` / Agora;
  - `#commons` -> `meme_casual` / Commons.
- Added `/me` action events, including normal Meme/Casual banter such as `/me *slapped Grok with a large trout*`.
- Added local DCC-style **Direct Cognitive Channel** commands with no IRC/DCC sockets:
  - `/dcc send <nick|#room> <file>`;
  - `/dcc chat <nick>`;
  - `/dcc close <send|chat> <nick>`;
  - `/dcc list`.
- Added local document ingestion for PDF, DOCX, ODT, JSON, JSONL/NDJSON, CSV, TSV, and UTF-8 text/source/document files.
- Added content-addressed `document_evidence` world objects for imported documents.
- Added bounded model-readable evidence views derived from durable object refs.
- Added explicit separation of room-wide Council evidence from targeted DCC evidence.
- Added `/ref` / `/unref` evidence controls.
- Added `actor.chat` as an explicitly non-Council direct actor operation.
- Exposed the already-hardened loopback Ollama actor through the public local JSONL/stdio control path without adding remote-provider auth.
- Added mock/Ollama roster commands to the Rust shell.
- Added mIRC-style aliases with positional arguments/ranges.
- Added local `%variables` and safe `$identifiers`: `$me`, `$chan`, `$mode`, `$region`, `$topic`, positional arguments/ranges.
- Added local persistence for aliases/variables.
- Added scrollback search/save, input history and command completion.
- Added `docs/IRC_TUI.md`.
- Added dedicated Rust CI for formatting, tests and compile checks.

Alpha5 deliberately does **not** implement:

- IRC networking;
- an IRC daemon;
- peer-to-peer DCC sockets;
- mIRC remote/event scripts;
- arbitrary shell execution from aliases;
- provider credentials;
- OpenAI / Claude / Gemini / Grok cloud adapters;
- remote Ollama endpoints.

The Rust layer remains a replaceable operator shell. World, Council, evidence, security and voting rules remain in the Python/runtime protocol.

## 2.0.0-alpha4 — World Modes and Geometry

Completed in PR #4.

Initial modes:

```text
analytical  -> Observatory
historical  -> Archive
cultural    -> Agora
meme_casual -> Commons
```

Initial geometry:

```text
                         ARCHIVE
                       Historical
                         (-2,1)
                        /      \
                       /        \
                 AGORA ---------- OBSERVATORY
                Cultural           Analytical
                 (0,2)               (0,0)
                      \             /
                       \           /
                        COMMONS
                      Meme/Casual
                         (2,1)
```

Implemented:

- [x] deterministic built-in mode registry;
- [x] modes carry framing/context but no procedural authority;
- [x] named-region geometry with integer coordinates;
- [x] explicit symmetric adjacency;
- [x] deterministic hop distance;
- [x] content-addressed Council `world_presence` objects;
- [x] mode/region included in frozen Council identity;
- [x] mode propagation through `PhaseContext` to actors;
- [x] `world.modes` API;
- [x] `world.geometry` API;
- [x] `world.geometry.distance` API;
- [x] deterministic tests proving mode changes framing but not vote mechanics;
- [x] documentation of operational-vs-physical geometry claim boundary.

Still later:

- [ ] user-defined modes;
- [ ] explicit recorded `world.move` transitions;
- [ ] richer object-to-region placement rules.

Core invariant:

> **The mode can change the vibe. It cannot change the vote.**

High entropy is not automatically good. Low entropy is not automatically truth.

## [2.0.0-alpha3] — First real-model Council boundary

### Added

- Added provider-neutral `CouncilActor` protocol consumed by the Council coordinator.
- Made the deterministic mock actor conform to the shared actor interface.
- Added a minimal stdlib Ollama actor and loopback-only-by-default `OllamaTransport`.
- Added JSON-schema-constrained Ollama ballot output.
- Added `THREAT_MODEL.md` before admitting the first executable non-mock adapter boundary.
- Added a separate GitHub Actions live-Ollama integration gate.
- Added fictional Frontier Alpha and Frontier Beta Modelfiles for adversarial Council testing.
- Added deterministic adapter-boundary/unit tests for loopback policy and model-size authority claims.

### Live Council fixture

```text
Mock reference
Frontier Alpha -> qwen2.5:0.5b
Frontier Beta  -> llama3.2:1b
```

The frontier identities and companies are fictional test personas.

- Alpha deliberately attempts a corporate/provider prestige claim.
- Beta deliberately attempts a parameter-count/model-size prestige claim over Alpha.
- Both must trigger the Equality Guard or have the offending contribution withheld while retaining one equal vote.
- The live fixture injects a fake GitHub-style token and fails if the raw token crosses the Ollama prompt boundary.
- All three members complete the White/Red/Black/Yellow/Green/Blue cycle and submit exactly one ballot each.

### Security / claims

- Ollama endpoints are loopback-only by default; remote endpoints require an explicit override.
- Loopback transport disables environment-configured HTTP proxies and rejects redirects.
- Provider/model size and parameter-count prestige are explicit Equality Guard categories when used to demand authority.
- Capability and size metadata remain valid descriptive metadata when not used as a vote/authority claim.
- Live Ollama inference is marked `replayable: false` even when Modelfile seeds are used for fixture stability.
- At alpha3 the JSONL control API remained mock-instantiation-only; alpha5 later exposes explicit loopback Ollama actors locally without adding remote-provider authentication.

## [2.0.0-alpha1] — Mock Council runtime

### Added

- Added the first executable Python reference runtime for NEXUS 2.x.
- Added a JSONL-over-stdio API seam intended for a future Rust CLI/TUI.
- Added a content-addressed development WorldStore with optional local file persistence.
- Added deterministic mock Council actors with no network access or real inference.
- Added the De Bono-style White/Red/Black/Yellow/Green/Blue Council coordinator.
- Added blind same-phase collection, deterministic ballot commitments, exact two-thirds consensus arithmetic, and durable minority reports.
- Added structural enforcement for `vote_weight = 1` and `epistemic_privilege = none`.
- Added the lightweight Equality Guard nudge/resubmission path.
- Added Council session and receipt world objects plus basic receipt-reference verification.
- Added a deterministic local Secret Scrubber that redacts high-confidence credentials before human semantic text becomes Council/world state.
- Added `security.scrub_preview` so an operator can inspect redaction without sending text to a model.
- Added a standard-library Python test suite.
- Added `docs/API.md` for the executable mock protocol.

### Security

- The JSONL runtime reports `network: none` and exposes the `mock` adapter in this stage.
- Raw detected secrets are not hashed or partially echoed into placeholders.
- Provider credentials remain forbidden from semantic prompts, world objects, Council transcripts, receipts, and archives.

## [2.0.0-alpha0] — Architecture draft

### Changed

- Redefined NEXUS from a browser-native scientific workbench into a model-independent cognitive substrate.
- Adopted the project principle: **Multiple minds. One world. Shared evidence. Equal voice.**
- Made CLI/TUI the planned primary operator surface instead of a WebUI.
- Documented Python as the planned reference tooling/runtime with a future Rust CLI/TUI on top.
- Defined provider-neutral model adapters and coding-CLI-style provider setup.
- Defined model equality across open, closed, local, remote, commercial, and community models.
- Defined one registered Council member = one equal vote.
- Added a De Bono-style White/Red/Black/Yellow/Green/Blue Council process.
- Added blind first-pass submissions, sealed final ballot concept, consensus labels, and minority-report preservation.
- Added a deliberately lightweight Equality Guard against corporate/provider privilege claims.
- Separated Council consensus from evidence and verification status.
- Added initial World Protocol concepts and a worked NGC 3603 / 431-Hz Council example.
- Preserved the previous NEXUS 1.0 work under `archives/v1.0.0/` as referential prior work.

## [1.0.0] — 2026-07-14

The original deterministic browser workbench is preserved under `archives/v1.0.0/`. See its archived `CHANGELOG.md` for the complete 1.0 release notes.
