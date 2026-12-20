# CTF Hunter MCP — Full Audit, ARTEX Comparison, and v0.5 Upgrade

**Date:** 2026-12-19
**Scope:** `/root/ctf-hunter-mcp` (v0.4.7 working tree → v0.5.0) compared against
`BaaRai/ARTEX` documentation and source layout (cloned to `/tmp/opencode/artex`
at commit `2da648a` for read-only inspection; no ARTEX code was executed or
copied).

> **Verification note.** ARTEX statements below are marked **verified** only
> when they are backed by files we read in the ARTEX repository (`README.md`,
> `docs/ARCHITECTURE.md`, `docs/MCP_SERVER.md`, `docs/MCP-CONTAINERS.md`, and
> the package layout). Proposed or unimplemented items are explicitly labeled
> as remaining work. CTF Hunter statements are backed by local source, tests,
> and benchmark runs.

---

## PHASE 1 — Complete MCP audit (pre-upgrade baseline)

### 1.1 Source and architecture

| Area | Baseline (v0.4.7 working tree) |
| --- | --- |
| Language / entry point | Python ≥3.12; `ctf_hunter_mcp.server:main` runs one `MCPServer` over **stdio** |
| Source size | 103 Python files pre-upgrade (105 after v0.5); ~52k top-level Python lines pre-upgrade (~60k including all src modules after v0.5), plus 257 active skills and a large playbook corpus |
| Core modules | `tools*.py` (MCP surface), `orchestrator.py` (solve engine/manager), `planner.py`, `classifier.py`, `flags.py`, `verification.py`, `workspace.py`, `db.py` (SQLite WAL), `playbooks.py` + `ingestion.py` + `knowledge.py` (FTS5 RAG), `specialists.py` (16-server stdio/HTTP proxy), `solver.py` / `browser.py` (Docker sandboxes), `pwn_ops.py` / `pwn_recon.py` / `ecb_oracle.py` / `ecdh_oracle.py` / `service.py`, `timeline.py` / `keyforge.py` / `leads.py`, `geolocation.py` / `khmer.py` |
| Tool surface | **272 `@mcp.tool` functions** across 28 tool modules |
| Persistence | SQLite `hunter.db` with 14 tables (`challenges`, `attachments`, `classifications`, `runs`, `steps`, `manual_steps`, `findings`, `candidates`, `verifications`, `stages`, `campaigns`, `knowledge`, `cache`, `meta`) |
| Safety defaults | `allow_network=false`, `enable_execution=false`, scoped URL checks for web tools, Docker solver/browser sandboxes, minimal-env host child processes, skill host fallback disabled by default |
| Test suite | 338 tests, all passing before changes |

### 1.2 Existing capabilities (verified by code/tests)

- Challenge lifecycle (`submit_challenge`, `analyze_challenge`, strategy,
  writeups); local artifact inspection with hashes, MIME, entropy, strings,
  embedded signatures, archive listings; lead/decoy discovery; UTC timeline and
  identity attribution; identity+event-time key forging with search ledger.
- Autonomous engine: bounded `ANALYZE → PLAN → EXECUTE → OBSERVE → VERIFY →
  ADAPT` loop; parallel initial recon; async technique timeouts with sealed
  contexts; failure dedup; dead-end failure records; budgets; cooperative stop;
  interrupted-run recovery; Neo4j sync; RAG playbook/work-up retrieval.
- 40+ real techniques across crypto, forensics, stego, web, reverse, pwn,
  OSINT, misc; custom Docker solver (`run_solver`), browser automation,
  managed listeners/stager/SMB/DNS/ADCS helpers, stateful TCP/TLS sessions,
  campaign solver, local oracle, gdb tracing, headless decompilation, VM triage,
  ARX inversion, sandbox sessions, challenge fingerprinting, flag provenance.
- Metered-service tooling: `service_classify`, `probe_target`,
  `target_health`, `crypto.ecb_oracle`, `ecdh_oracle_attack`, `tag_search`,
  `verify_service_flag`, `record_service_acceptance`; pwn recon pipeline
  (`pwn_plan`, seccomp decode, libc profiling/cache, gadgets, ORW chains, heap
  simulation/replay, crash triage, `record_artifact_recovery`).
- Specialist proxy for 16 configured MCP servers with lazy connection, tool
  search/cache, argument inference, and handoff orchestration.
- Executable skills corpus, skill execution in Docker, playbook validation,
  ingestion pipeline for PDF/HTML/GitHub/writeups, learning from verified
  solves.

### 1.3 Audit findings / weaknesses (confirmed before modification)

1. **No structured artifact graph.** Attachments and extracted files were
   tracked only as ad-hoc `derived_files` lists in `TechniqueContext` and
   findings metadata. There was no persistent relationship model
   (parent → child, shared clue), no artifact scan coverage, and no guarantee
   a nested file would be revisited after a restart.
2. **No investigation hypotheses.** `planner.HYPOTHESES` were static
   category text used only to build strategy output; findings did not support,
   refute, or rank them, and there was no way to track an investigation's open
   questions across runs.
3. **No multi-stage engine.** `archive.extract` and archive scanning were
   per-technique; nested archives inside archives were not recursively
   materialized as first-class artifacts; there was no automatic orchestration
   of `discover → extract → scan → correlate → fragment-join → verify`.
4. **Fragmented flags were unrecoverable.** `find_flags` required a complete
   `PREFIX{...}` match; split flags across files/lines had no reconstruction
   path.
5. **Flag detection gaps.** No configurable extra flag patterns beyond one
   challenge regex; no `\x`/`\u`/octal/HTML-entity/ROT47/reverse decoders; no
   zero-width/full-width normalization; no explicit transformation history on
   candidates; `scan_bytes` decoded raw bytes as Latin-1 only, missing UTF-8
   obfuscation; `scan_file` read up to 256 MiB fully into memory instead of
   streaming.
6. **No resume of completed work.** Interrupted runs were marked recovered,
   and failed evidence was skipped, but a new run re-executed techniques that
   had already succeeded on the same evidence. There were no run checkpoints
   carrying phase/completion state.
7. **Weak failure introspection.** Failed steps were stored, but there was no
   classification (`missing_dependency`, `timeout`, boundary, bad input) and no
   automatic alternative-technique proposal. Failure records were manually
   curated dead ends only.
8. **Tool surface bloat.** 272 tools are registered upfront; ARTEX's remote
   surface is 10 tools and its internal agent surface is searchable. This
   remains a context/tool-selection limitation (not fully solved by adding
   investigation tools; see roadmap).
9. **Execution isolation was partial.** Only `run_solver`, browser, skills, and
   selected pwn ops are containerized; many analysis binaries run host-side
   under sanitized environment and opt-in flags. ARTEX defaults to disposable
   per-task workers and an egress allowlist proxy.
10. **No human approval UI, recording MITM proxy, remote authenticated MCP
    endpoint, encrypted secrets at rest, provider pool, or web dashboard** —
    platform features outside a stdio CTF server's current scope but real gaps
    versus ARTEX.
11. **Decoy false-positive bug discovered during upgrade testing.**
    `leads.extract_decoys` matched a single generic term (`analyst`, `triage`,
    `instruction`, …) on any line containing a flag; legitimate artifacts
    (CloudTrail `benchmark-analyst`, C source with `flag{...triage}`) could be
    classified as embedded decoys, causing verification to reject the real
    flag. Fixed in v0.5.0 (see Phase 8).
12. **Performance/environment note.** The local retrieval DB is 2.3 GiB, so
    benchmark wall-clock is dominated by retrieval latency (~9 s/case in the
    post-upgrade environment vs ~2 s in the stored November baseline), not by
    the new investigation code. Counts/rates are comparable; times are not
    strictly comparable across dates.

### 1.4 Hardcoded limitations found

- `flags.MAX_CANDIDATE = 512`, `MAX_DECODE_DEPTH = 2`, `MAX_DECODE_NODES = 80`.
- `flags.scan_file` default read cap 256 MiB, archive recursion depth 3,
  100 members / 64 MiB per member / 128 MiB total; `workspace.safe_extract`
  bounded by `MAX_ARCHIVE_MEMBERS`/`MAX_ARCHIVE_BYTES`.
- `SolveBudget` defaults: 30 techniques, 600 s, 3 parallel, 20 external calls;
  `initial_parallel_limit` caps first phase at min(parallel, 3, remaining).
- `specialists.py` statically loads `config/specialists.json`; no runtime
  profile authority before v0.5.
- `planner` scores techniques using category priority, global success stats,
  and cost; failures are challenge-scoped and not used to demote unrelated
  challenges.

---

## PHASE 2 — ARTEX feature comparison and gap analysis

### 2.1 Verified ARTEX capabilities (sources read)

| Capability | Evidence in ARTEX repo |
| --- | --- |
| Self-hosted Go backend + embedded Next.js UI + PostgreSQL | `README.md` Architecture/Homepage; `docs/ARCHITECTURE.md` package map |
| Dual graph (asset graph: companies/assets/scope; exploration graph: exploration nodes/intents/activity/coverage; finding anchors) | `docs/ARCHITECTURE.md` §1, §3 |
| Planner/worker/multi-agent loop, goal decomposition & scope extraction, multi-round shared todolist, human-in-the-loop mainagent, interactive PTY workers | `README.md`, `docs/ARCHITECTURE.md` §3/§4 |
| Standalone stdio MCP server with **10 tools**: `artex_health`, `artex_list_tasks`, `artex_get_task`, `artex_list_findings`, `artex_get_task_coverage`, `artex_get_task_frontier`, `artex_get_task_egress`, `artex_get_task_report`, `artex_create_task`, `artex_start_finding_retest`; Bearer JWT; no redirect following; strict positive-int IDs; 1 MiB input / 512 KiB response caps; **approvals intentionally not exposed** | `docs/MCP_SERVER.md` |
| MCP client registry: HTTP/SSE (`mcphttp`) and stdio servers, tool discovery/caching, `mcp__server__tool` namespacing, per-agent visibility | `README.md`, `docs/ARCHITECTURE.md`, `docs/MCP-CONTAINERS.md` |
| Task-scoped stdio MCP containers by runner-admin profile file (`ARTEX_MCP_PROFILES_FILE`); LLM/DB cannot choose images/commands/mounts; credential-style env rejected; read-only rootfs, no caps, task network + scoped egress proxy; REA/JADX example | `docs/MCP-CONTAINERS.md` |
| Container sandbox default (`ARTEX_SANDBOX=required`) for agent commands; disposable per-task worker; egress allowlist proxy; no local fallback | `README.md` Container Sandbox |
| Recording MITM proxy + browser extension traffic capture; evidence snapshots bound to findings; replay/rewrite/HAR/tamper docs | `README.md`, `docs/ARCHITECTURE.md` §3 |
| Approval/intercept gates: target gate, argv-prefix grammar, pins, risk scoring, audit history; human-only approvals | `docs/ARCHITECTURE.md` package map §5, `intercept`/`guard` packages |
| Dial-time pinned dialer + redirect check to defeat DNS rebinding | `docs/ARCHITECTURE.md` ADR-002 |
| Noise governor (`egress`: per-host token bucket, jitter, concurrency caps, backoff) | `docs/ARCHITECTURE.md` §2/§3 |
| Nonce-tagged untrusted-output boundary for tool results | `docs/ARCHITECTURE.md` ADR-001 |
| AES-256-GCM encrypted secrets at rest with per-column AAD; JWT keys outside data dir | `docs/ARCHITECTURE.md` §5; `README.md` Security |
| JWT auth, first-run setup token, login rate limit, reverse-proxy/HSTS guidance, SSE | `README.md` |
| Provider pool/rotation/failover, raw wire capture, per-role models, local Ollama | `README.md` Multi-provider workers; `docs/ARCHITECTURE.md` |
| Dreamer background memory consolidation, chat bridge, notifications (email/webhook/Telegram/Slack/Teams/Feishu/DingTalk/WeCom), sidequestion operator Q&A | docs directory + `docs/ARCHITECTURE.md` package map |
| Skills as `SKILL.md` per directory; Helm chart; compose overlays; GHCR images; SBOM/provenance attestations; S3 archive storage | `README.md`, repository layout |

Nothing in this table is inferred from marketing pages; unofficial clones and
third-party claims were ignored.

### 2.2 Feature matrix

Columns: **Implementation** describes what v0.5.0 actually contains after this
work. "Not implemented" is stated plainly where no code exists.

| Feature | ARTEX (verified) | My MCP before | Gap | Priority | Implementation (v0.5.0) |
| --- | --- | --- | --- | --- | --- |
| MCP server tool surface | 10 ops tools, strict caps | 272 tools, no caps on tool args | Large surface & no remote auth | P2 | **Partial**: 289 tools now; investigation tools bounded; surface trimming remains roadmap |
| External operator MCP endpoint | Bearer JWT, no redirects, strict IDs, approvals excluded | stdio only, local trust | Remote/IDE control missing | P2 | **Not implemented** (stdio attack surface is smaller; roadmap) |
| Dynamic MCP client / tool discovery | Yes, HTTP/SSE + stdio, cached, namespaced | Static 16-specialist registry | No runtime onboarding | P2 | **Partial**: existing static proxy + admin-pinned profiles; dynamic registry roadmap |
| Admin-pinned stdio MCP profiles | Runner-owned profile file; credential env refusal | Config-file command/args/env | Model/config could pick commands | P1 | **Implemented** (`CTF_HUNTER_SPECIALIST_PROFILE_FILE`, profile-authoritative, forbidden env validation, `profile_error`) |
| Per-task MCP/worker containers | Yes, default required, egress allowlist | Only solver/browser/skills/pwn ops sandboxed | Host-side analyzer execution | P1 | **Not implemented** this cycle (existing solver/browser isolation retained; roadmap) |
| Dual graph | Asset + exploration graph | Run steps/findings; no graph query model | No artifact/exploration relationships | P1 | **Implemented CTF equivalent**: `artifacts`, `artifact_edges`, `hypotheses`, `investigation_events`; graph/query tools |
| Multi-stage artifact investigation | Not artifact-file-centric | Per-technique ad hoc extraction | Nested chain/tracking missing | P1 | **Implemented**: bootstrap extraction/edges, scan coverage, correlation, fragment join, next actions, export |
| Hypotheses with evidence | Planner intents/exploration nodes | Static planner hypothesis text | No ranking/support tracking | P1 | **Implemented**: seeded + manual hypotheses, statuses, evidence, rank score, automatic updates |
| Fragmented/multi-file flags | N/A (pentest platform) | Not supported | Miss split flags | P1 | **Implemented**: `reconstruct_fragments`, `reconstruct_flag_fragments`, auto-run in scan and engine |
| Obfuscated/escaped flags + provenance | N/A | Limited decoders; no history | Miss escapes/obfuscation, weak provenance | P0 | **Implemented**: escapes/HTML/ROT47/reverse/zero-width/fullwidth/UTF-8 pass, `transform_history`, extra patterns |
| Checkpoint / resume | Pause/cancel/steer/delete barrier; interrupted recovery | Interrupted-run recovery, failure skip; no success skip/checkpoints | Repeats completed work | P1 | **Implemented**: per-run checkpoints/events, `resume=true` skips succeeded dedup, `investigation_resume_state` |
| Failure analysis | Audit/approval history; task activity | Dead-end records; raw failed steps | No classification/alternatives | P1 | **Implemented**: `investigation_failure_analysis`, classified reasons, alternative techniques, hypothesis negative evidence |
| Untrusted output boundary | Nonce-tagged markers | Docs/skills framed; no nonce boundary | Prompt-injection boundary | P2 | **Partial**: artifact text treated as data; no nonce-tag wrapper (roadmap) |
| Approval UI / target gate / argv rules | Human-only UI approvals, intercept rules | Explicit per-call booleans + URL scope checks | No operator approval console | P2 | **Not implemented** (stdio server; booleans remain; approvals not bypassable) |
| Recording MITM proxy / browser extension | Yes, evidence snapshots | Transcript hashes, evidence refs | No automatic traffic capture | P2 | **Partial**: stronger artifact/fragment evidence; proxy roadmap |
| Dial-time pinned dialer / DNS rebinding | PinnedDialer + RedirectCheck | URL scope validation; no dial-time pinning | Rebinding edge case | P2 | **Not implemented** (roadmap) |
| Noise governor | Per-host token bucket/backoff | Scope + budgets; no adaptive throttling | Target pressure control | P3 | **Not implemented** (roadmap) |
| Secrets at rest encryption | AES-256-GCM, per-column AAD | Env config; DB records | Stored secret encryption | P3 | **Not implemented** (roadmap) |
| Web UI / SSE dashboard | Next.js embedded, live stream | stdio tools, Markdown reports, JSON export | Operator UX | P3 | **Not implemented** (out of stdio scope; JSON/Markdown export added) |
| Provider pool / rotation / wire capture / Ollama | Yes | Host/OpenCode chooses model | Multi-provider autonomy | P3 | **Not implemented** (host responsibility; N/A) |
| Notifications / chat bridge / sidequestion | Yes | None | Remote operator channel | P3 | **Not implemented** (roadmap) |
| Dreamer background memory | Documented opt-in | Manual `learn_from_solve`/ingest | Background consolidation | P3 | **Partial** existing explicit learning; no background daemon |
| Helm / compose / SBOM / provenance / S3 | Yes | venv + optional Docker scripts | Enterprise ops packaging | P3 | **Not implemented** (documented install path remains) |
| CTF-specific techniques & verification | Generic pentest findings | Deep 40+ techniques, verification ladder, flags/decoy honesty | ARTEX has no CTF solver | P0 | **Retained and extended** (see Phase 3) |
| Tool health monitoring | Task/traffic telemetry | `readiness_report`, `get_server_status` | Aggregated local binary health | P2 | **Implemented**: `tool_health` available/missing in `get_server_status` |
| Large-file processing | Traffic retention/archive | Bounded full read | Memory spikes | P2 | **Implemented**: streaming `scan_file` with overlap; scan caps remain explicit |
| Decoy false-positive hardening | N/A | Generic-term heuristic | Real flags rejected | P0 | **Fixed**: explicit instruction language after flag-stripping; regression tests |

### 2.3 Prioritized gap analysis

**P0 — correctness/quality (implemented in v0.5.0):**
- Flag decoding/provenance upgrades and configurable patterns.
- Fragment reconstruction across files.
- Decoy heuristic false-positive fix (discovered during regression benchmark;
  two fixed-suite flags were initially misclassified and are now restored).
- Artifact-centered multi-stage investigation graph and hypotheses.

**P1 — major architecture (implemented or partially):**
- Implemented: admin-pinned specialist profiles, resume with checkpoints,
  failure analysis, correlation, next-action ranking, export.
- Partial: execution isolation (solver/browser only), untrusted output frame
  (artifact-as-data only), evidence capture (no proxy).
- Remaining: container-by-default worker/egress architecture; per-task MCP
  containers; pinned dialer.

**P2 — workflow/platform (remaining unless noted):**
- Dynamic MCP client registry and tool visibility binding.
- Remote authenticated MCP endpoint with strict caps and approval exclusion.
- Recording traffic proxy / replay, dial-time pinning, approval UI.
- Tool-surface reduction (deferred/meta-tool loading) — partially mitigated by
  `ctf-arsenal` gateway but all schemas are still exposed there.

**P3 — operational scale (remaining):**
- Web UI/SSE, notifications/chat bridge, secret encryption at rest, provider
  pool/wire capture, noise governor, Helm/SBOM/S3 packaging, background memory
  daemon.

---

## PHASE 3 — Advanced CTF capability map

| # | Capability area | Existing tools/techniques | v0.5 additions |
| --- | --- | --- | --- |
| 1 | Digital forensics | `analyze_challenge`, `forensics_autotriage`, `carve.signatures`, `forensics.logs/git/memory_strings`, timeline, keyforge, decoys | Artifact graph, nested extraction, scan coverage, correlation, export |
| 2 | Network/PCAP | `pcap_triage`, `pcap_tls_decrypt`, `decode_dns_exfil`, HTTP object export, `ws_probe`, `http_session_*` | Artifact evidence for pcap objects; correlation of shared infrastructure clues |
| 3 | Memory forensics | `memory_triage` (Volatility 3), `forensics.memory_strings`, VolPilot specialist | Hypotheses seeded from memory artifacts; next actions |
| 4 | Disk/filesystem | `disk_triage`, `disk_extract`, `carve.signatures`, `carve.binwalk`, SleuthKit | Nested artifact registration from extracted trees; coverage tracking |
| 5 | Windows/Linux artifacts | `evtx_triage`, `registry_triage`, `lnk_triage`, `prefetch_triage`, `browser_triage`, `email_triage`, `document_triage`, `usb_hid_decode`, `pcap_tls_decrypt` | Correlation + hypothesis evidence across artifact kinds |
| 6 | Steganography | `image_layers`, `audio_spectrogram`, `stegseek_crack`, `stego_extra`, `dtmf_decode`, `sstv_decode`, `barcode_decode`, palette sampler | Escaped/obfuscated flag decoders; artifact scan status; fragment reconstruction |
| 7 | Reverse engineering | ELF/PE/static techniques, `decompile_headless`, `decompile_managed`, `wasm_triage`, `unpack_binary`, `pyinstaller_extract`, `binary_buildinfo`, `vm_triage`, `arx_invert`, GhidraMCP handoff, `run_solver` | `run_technique` hypothesis-driven execution; artifact graph for binaries/resources |
| 8 | Web application | Scoped recon, `web_fuzz`, `sqlmap_scan`, `ssti_probe`, `js_analyze`, `http_session_*`, `jwt_*`, `gopher_url`, `php_filter_chain`, `ws_probe`, `browser_automation`, GraphQL/API techniques | Correlation of endpoints/tokens across JS/HTML/logs; extra flag patterns |
| 9 | Cryptographic implementation verification | `rsa_attack`, `rsa_batch_gcd`, `xor_crack`, `aes_crypt`, `hash_extend`, `ecdsa_nonce_reuse`, classical cracker, ECB/ECDH oracle attacks, `lcg_recover`, `mt19937_clone`, keyforge ledger | Transform history on candidates; UTF-8/obfuscation detection; regression tests |
| 10 | OSINT | Indicator extraction, GitHub search/ingest, geolocation (`geo_*`), Khmer OCR/transliteration, DNS/WHOIS | Cross-artifact correlation of domains/emails/URLs/usernames; hypothesis seeding |
| 11 | Miscellaneous | Encodings, esolangs, archives, structured data, custom solver, campaigns, sandbox sessions | Fragment reconstruction; nested archive extraction; decoy hardening |
| 12 | Audio/signal | `audio_spectrogram`, `audio_lsb`, `dtmf_decode`, `sstv_decode`, audio tools | Escaped/encoded flag decoders; artifact coverage |
| 13 | Documents/databases | `document_triage`, PDF/Office macros, `sqlite_triage`, browser SQLite, email triage, ingestion (`ingest_pdf` etc.), `--` SQLite WAL technique | Nested artifact extraction/edges; correlation; decoy-aware scanning |
| 14 | Encoding/transformation | Recursive base64/base32/hex/URL/ROT13/binary/base58 decoders, classical ciphers, `decode_blob` | Added escapes/HTML/ROT47/reverse, zero-width/fullwidth, extra patterns, history |
| 15 | Multi-category/multi-stage | Planner, skills, playbooks, specialist orchestration, `run_solver`, stateful sessions | Investigation engine: discovery → extraction → scan → correlate → hypotheses → failure analysis → resume → export |

Artifacts are always treated as untrusted data: extraction uses
`workspace.safe_extract` (no traversal, byte/member caps), decoy/prompt
injection claims are stored as findings and rejected by verification, and all
evidence keeps source/path/hash/offset/transform history.

---

## PHASE 4–7 — Implemented architecture and behavior

### Phase 4: Multi-stage investigation engine (`investigation.py`)

- **Artifact identification/discovery:** `bootstrap()` registers attachments,
  fingerprints MIME/kind/entropy/embedded signatures/archive listings, safely
  extracts nested archives (depth/count bounded), creates `extracted_from`
  edges, and is idempotent by `(challenge_id, path)`.
- **Relationship tracking & history:** `artifacts` + `artifact_edges` +
  `investigation_events`; `artifact_graph()` returns nodes/edges/roots/children
  and coverage stats.
- **Correlation & evidence graph:** `correlate()` indexes clues per artifact,
  stores shared-entity findings, adds `shares_<kind>` edges (bounded).
- **Hypotheses:** seeded from classifier category hypotheses and artifact kinds;
  manual add/update; automatic support/confidence from technique results and
  verifications; ranked by evidence, status, and untried techniques.
- **Revisit/overlooked evidence:** `overlooked_evidence()` reports unscanned or
  errored artifacts, unextracted archives, unreviewed embedded signatures,
  untested hypotheses, weak candidates, and skipped-large artifacts;
  `next_actions()` turns these plus failures into tool calls.
- **Resume:** `resume_state()` + per-run `checkpoint` events; `start_autonomous_solve(resume=true)`
  skips dedup keys with prior `ok`/`success` steps.
- **Decoys:** `_index_attachment_decoys()` runs before scanning so planted
  flags are rejected even when `analyze_challenge` was skipped.
- **Evidence preservation:** original files are never modified; derived files
  live under `extracted/investigation/<artifact_id>/`; exports write
  `evidence/investigation.json` and `reports/investigation-<id>.md`.

### Phase 5: Persistent problem solving

- Failure analysis classifies failed/timeout steps and pairs each with up to
  three alternative registered techniques (excluding previously failed ones).
- Technique results attach **positive or negative evidence** to linked
  hypotheses; timeouts/failures lower linked confidence; candidates raise it
  and mark `supported`; verification promotes at most the two strongest
  hypotheses (prevents one candidate from marking every hypothesis correct).
- Repeated identical failures remain skipped via `dedup_key`; on resume,
  successful evidence is skipped too; budgets/stop/technique limits prevent
  loops; `run_technique` seals timed-out contexts so late writes are refused.
- Flag honesty remains: only platform/service acceptance yields `verified`;
  decoy findings are rejected; weak candidates stay `candidate`.

### Phase 6: Flag discovery and validation

- Patterns: challenge `flag_regex` + `CTF_HUNTER_FLAG_PATTERNS`; validated and
  bounded (`compile_flag_regexes`).
- Representations: raw bytes, UTF-8 text, UTF-16LE, base64/base32/hex/base58/
  URL/ROT13/binary, plus new escapes (`\x`, `\u`, `\U`, octal), HTML entities,
  ROT47, reverse, zero-width removal, NFKC full-width folding.
- Fragments: head/tail/token parser + bounded deterministic joins; only values
  matching a flag pattern are emitted; integrated across text artifacts.
- Candidate records carry source, method, confidence, transform history,
  artifact path/SHA-256/offset, and verification evidence; dedup by value;
  decoy findings rejected; false-positive mitigation via explicit instruction
  language and known decoy sets.
- New: `verification.verify` treats `artifact` evidence as strong provenance.

### Phase 7: Performance, reliability, and observability

- Streaming `scan_file` (48 MiB threshold, 32 MiB chunks, 1 MiB overlap) with
  per-chunk offset correction; scan caps remain explicit and reported as
  `skipped_large` with next action.
- Parallel initial recon retained; async timeouts sealed contexts; SQLite WAL;
  file-report cache retained.
- Structured investigation events/checkpoints; `investigation_export`; tool
  health summary; specialist profile errors surfaced; failure classification;
  reproducible analysis steps in export (`manual_steps` + runs/events).
- Isolated execution environments: existing Docker solver/browser sandboxes,
  read-only root, dropped capabilities, per-call network modes; no new host
  execution introduced by the investigation engine (extraction is pure Python
  with caps; no archive executables run).
- Context compression: all new outputs are bounded/trimmed; `investigation_status`
  returns compact summaries; exports avoid dumping events in the default
  response when `write_files=true`.
- Adaptive depth remains budget-driven; complexity classification and
  artifact counts can be used by callers; per-call `limit`/budget fields guard
  investigation operations.

### Updated architecture diagram

```mermaid
flowchart TB
  HOST[OpenCode / MCP Host] -->|stdio JSON-RPC| MCP[ctf-hunter MCP server]
  MCP --> TOOLS[tools*.py 289 tools]
  MCP --> INV[tools_investigation.py]
  TOOLS --> RUNTIME[runtime.py Settings + SQLite]
  INV --> IENG[InvestigationEngine]
  RUNTIME --> DB[(hunter.db: challenges, runs, steps, findings, candidates, verifications, artifacts, artifact_edges, hypotheses, investigation_events, ...)]
  IENG --> DB
  TOOLS --> ENGINE[SolveManager / SolveEngine]
  ENGINE --> PLAN[planner + classifier + RAG playbooks/skills]
  ENGINE --> TECH[40+ techniques / skills]
  ENGINE --> IENG
  TECH --> FLAGS[flags.py: patterns, decoders, fragments, streaming]
  TECH --> SANDBOX[Docker solver / browser]
  ENGINE --> VERIFY[verification.py: format + evidence + CTFd/service]
  TOOLS --> SPEC[SpecialistManager: 16 servers + admin profiles]
  TOOLS --> PLAY[PlaybookStore / ingestion / skills]
  IENG --> EXP[evidence/investigation.json + reports/*.md]
```

---

## PHASE 8 — Implementation requirements check

- **Preserved working functionality:** all pre-existing tests pass; benchmark
  solve rate remains 18/18.
- **MCP protocol compatibility:** stdio server unchanged; 17 additive tools;
  `mcp.list_tools()` returns 289 tools.
- **Modular architecture:** new `investigation.py` and
  `tools_investigation.py`; targeted edits in `flags.py`, `db.py`,
  `orchestrator.py`, `verification.py`, `leads.py`, `specialists.py`,
  `tools.py`, `server.py`; no rewrite of unrelated modules.
- **Real code, no placeholders/fake integrations:** every new tool executes
  local code and returns persisted results; external providers still report
  availability honestly.
- **Authorization boundaries:** `run_technique` requires explicit
  `allow_network`/`allow_execution`; existing scope/network/execution defaults
  unchanged; no auto-submission added.
- **Untrusted artifacts:** safe extraction, decoy indexing, capped reads, no
  execution of extracted files.
- **Original evidence preserved:** workspace attachments untouched; exports and
  derived artifacts in distinct directories; candidate evidence carries
  hashes/paths/offsets.
- **Error handling:** every tool returns `_error` envelopes; investigation
  integration points are guarded in the engine/analyze path; malformed archives
  recorded as events/status, not crashes; profile errors disable specialist
  safely.
- **Documentation:** architecture, tools, verification, README, changelog,
  `.env.example`, this audit document, tests, and benchmark script updated.

---

## PHASE 9 — Testing and benchmarking

### Automated tests

- Existing suite: 338 tests pass.
- New tests: `tests/test_flags_upgrade.py`, `tests/test_investigation.py`,
  `tests/test_specialist_profiles.py` — 19 new tests, **357/357 passing**.
- `tests/test_mcp_stdio.py` now also asserts the 17 new investigation tools are
  registered over the stdio MCP handshake.
- Fixture coverage includes: escaped/HTML/Unicode/Rot47/reversed flags,
  zero-width/full-width obfuscation, extra flag patterns, split fragments,
  streaming boundary flags, nested archive recovery, decoy rejection (including
  the `analyst`/`triage` false-positive regression), artifact graph/edges,
  correlation, hypotheses, `run_technique`, failure classification, resume
  skip/checkpoint, exports, and profile security policy.

### Benchmark results

#### Fixed 18-case challenge suite (authorized offline fixtures)

Artifacts: `benchmarks/results/after-investigation-upgrade.json` and
`reports/benchmark-after-investigation.{json,md}`; baseline:
`benchmarks/baseline/challenge_suite_deadend.json`.

| Metric | Baseline (stored Nov run) | After v0.5.0 | Notes |
| --- | ---: | ---: | --- |
| Cases / errors | 18 / 0 | 18 / 0 | same suite |
| Solve rate (ground-truth oracle) | 1.0000 (18/18) | **1.0000 (18/18)** | no regression |
| Strong candidates | 1.0000 (18/18) | **1.0000 (18/18)** | restored after fixing decoy false-positive during regression testing |
| Planned-technique hit | 1.0000 | 1.0000 | |
| Executed-technique hit | 0.7778 | 0.7222 | minor plan-order shift (one case solved earlier by scan) |
| Executed technique calls | 121 | 127 | +6 across 18 cases |
| Unnecessary calls | 56 (0.4628) | 66 (0.5197) | +10; +6 total calls |
| Duplicate calls | 0 | 0 | |
| Repeated dead ends | 0 | 0 | dead-end avoidance preserved |
| Mean solve time (s) | 3.891 | 13.946 | **not directly comparable**: retrieval DB is now 2.3 GiB; retrieval latency rose 2079→8899 ms/case (4.3×) |
| Median solve time (s) | 3.039 | 10.230 | same retrieval/DB effect |
| p95 solve time (s) | 9.237 | 28.214 | same |
| Retrieval hit@5 / MRR | 0.7778 / 0.7500 | 0.5000 / 0.4444 | stored baseline predates current corpus/retriever state |
| Retrieval strict hit@5 | 0.3889 | 0.3333 | |

Regression testing caught a real issue before finalizing: the first upgraded
rerun classified the planted flags in two cases as decoys (16/18 strong
candidates), because the old decoy heuristic matched generic words (`analyst`,
`triage`) and words inside flag bodies. Tightening `leads.extract_decoys` to
require explicit instruction language after stripping flag-shaped substrings
restored 18/18 strong candidates without weakening the real decoy tests.

#### Investigation upgrade benchmark (v0.5 multi-stage fixtures)

Artifact: `benchmarks/results/investigation-benchmark.json`; script:
`scripts/benchmark_investigation.py`.

| Metric | Shallow raw-regex baseline | Investigation pipeline (v0.5) |
| --- | ---: | ---: |
| Fixture flag detection | 2/6 (0.3333) | **6/6 (1.0000)** |
| Cases with false positives | 1 (planted decoy) | **0** |
| Multi-stage feature checks | n/a | **5/5 passed** (nested extraction, fragment reconstruction, decoy rejection, correlation, URL-decode detection) |
| Total fixture duration | n/a | 3.806 s (includes 50 MiB streaming case) |
| Peak memory (RSS) | n/a | 325.9 MB |
| Resume after partial run | n/a | **success** (1 completed technique skipped, `resume_success=true`, 0.249 s) |
| Failure classification | n/a | **success** (`missing_dependency`, 0.005 s) |

Fixture coverage: easy plain text; nested archives with an escape-encoded flag;
split multi-file flag; zero-width obfuscated flag plus planted decoy; shared
clues + URL-encoded flag; 50 MiB streaming scan across a chunk boundary. The
shallow baseline only ran `find_flags` on raw bytes (no decoding, extraction,
fragments, obfuscation, or multi-stage scan).

---

## PHASE 10 — Deliverables

### 10.1 Tool inventory (new in v0.5.0)

17 new tools: `investigation_bootstrap`, `investigation_status`,
`investigation_artifact_graph`, `investigation_scan_artifacts`,
`investigation_reconstruct_fragments`, `reconstruct_flag_fragments`,
`investigation_correlate`, `list_hypotheses`, `add_hypothesis`,
`update_hypothesis`, `rank_hypotheses`, `investigation_overlooked_evidence`,
`investigation_next_actions`, `investigation_failure_analysis`,
`investigation_resume_state`, `investigation_export`, `run_technique`.
Total: **289** tools.

### 10.2 Installation (fresh checkout)

```bash
cd /root/ctf-hunter-mcp
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e '.[dev]'
cp .env.example .env   # edit if needed
.venv/bin/python -m pytest -q
```

Run stdio server: `.venv/bin/python -m ctf_hunter_mcp`. Optional Docker
sandboxes are built from `docker/` scripts (solver, browser) as before.

### 10.3 Configuration examples

```dotenv
# Extra competition prefixes (one regex per line)
CTF_HUNTER_FLAG_PATTERNS=COMP\{[a-z0-9_]+\}
# Investigation engine
CTF_HUNTER_INVESTIGATION_ENABLED=true
CTF_HUNTER_INVESTIGATION_MAX_DEPTH=3
CTF_HUNTER_INVESTIGATION_MAX_ARTIFACTS=200
# Admin-pinned specialist profiles
CTF_HUNTER_SPECIALIST_PROFILE_FILE=/srv/ctf/profiles.json
```

`profiles.json`:

```json
{
  "profiles": {
    "my-specialist": {
      "command": "/opt/specialist/bin/server",
      "args": ["--stdio"],
      "env": {"SAFE_MODE": "1"},
      "cwd": "/opt/specialist",
      "startup_timeout": 45,
      "call_timeout": 180,
      "enabled": true
    }
  }
}
```

Profile env keys matching `*_KEY`, `*_TOKEN`, `*_PASSWORD`, `*_PASSWD`,
`*_SECRET`, or `CTF_HUNTER_*` are refused; the specialist is disabled with
`status="profile_error"` and the error is returned by `list_specialists` /
`specialist_health`.

### 10.4 Dependencies

Unchanged Python package dependencies (`mcp>=2.3,<3`, `pydantic`,
`pydantic-settings`, `pillow`, `cryptography`, `pypdf`, `beautifulsoup4`,
`requests`, `openlocationcode`, `numpy`, `python-evtx`, `pylnk3`, `sstv`,
`libscca-python`; optional `neo4j`; dev `pytest`, `pytest-asyncio`, `qrcode`).
Optional external tools/sandboxes are reported by `readiness_report` and
`get_server_status.tool_health`; no new mandatory dependencies were added.

### 10.5 Usage examples

```python
# Create challenge with custom regex
c = submit_challenge(
    name="Multi-stage bundle",
    description="Recovered files hide an encoded flag.",
    category="forensics",
    flag_regex=r"flag\{[a-z0-9_]+\}",
    files=["/path/to/bundle.zip"],
)
cid = c["challenge_id"]

# 1) Bootstrap/extract/graph + hypotheses
investigation_bootstrap(challenge_id=cid, scan=True)

# 2) Inspect state and prioritized next actions
investigation_status(challenge_id=cid, include_graph=True)
investigation_next_actions(challenge_id=cid)

# 3) Hypothesis-driven single technique
run_technique(challenge_id=cid, technique_id="scan.raw")

# 4) Correlate across artifacts and reconstruct split fragments
investigation_correlate(challenge_id=cid)
investigation_reconstruct_fragments(challenge_id=cid)

# 5) Resume a previous run, skipping succeeded techniques
investigation_resume_state(challenge_id=cid)
start_autonomous_solve(challenge_id=cid, resume=True)

# 6) Failure introspection and export
investigation_failure_analysis(challenge_id=cid)
investigation_export(challenge_id=cid, write_files=True)
```

### 10.6 Remaining limitations

1. Tool catalog remains large (289 tools); no lazy/deferred schema loading.
2. Host-side analysis binaries are still not container-by-default; only the
   solver/browser/skills and selected pwn paths are sandboxed.
3. No recording MITM proxy or automatic raw HTTP evidence capture; evidence is
   explicit artifact/transcript provenance.
4. No untrusted-output nonce framing for every tool result.
5. No dial-time pinned dialer/DNS-rebinding-proof DNS check in the web tools.
6. No remote authenticated MCP endpoint, web UI/SSE dashboard, approval console,
   chat bridge/notifications, provider pool/rotation, secret encryption at rest,
   or Helm/SBOM/S3 packaging.
7. Fragment reconstruction is bounded to 24 parts/50 candidates and text-kind
   artifacts; it does not brute-force arbitrary encodings across arbitrary
   binary splits.
8. Streaming scan does not apply recursive decode/archive processing across
   chunk boundaries (raw/UTF-8/UTF-16 scanning only for very large files).
9. Structured benchmark wall-clock times are affected by the 2.3 GiB local
   retrieval database; compare rates/counts across runs, not absolute seconds.
10. ARTEX comparison was documentation/source-layout based; no ARTEX runtime
    behavior was executed.

### 10.7 Future improvement roadmap

- **P1:** container-by-default worker execution with egress allowlist and
  admin-pinned per-task stdio MCP containers; untrusted-output nonce boundary;
  dial-time pinned DNS resolution and redirect re-check.
- **P2:** lazy tool loading/meta-tool gateway to reduce the 289-tool catalog;
  optional remote ops MCP endpoint with Bearer auth, no redirects, strict ID
  validation, payload caps, and approvals excluded; lightweight recording proxy
  for HTTP evidence; traffic adapters/correlation.
- **P3:** encrypted secrets at rest, provider pool/rotation with wire recorder,
  web UI/SSE dashboard, notifications, background memory consolidation
  (Dreamer-style), Helm/SBOM/S3 packaging, noise governor.
- **Investigation depth:** binary/embedded-file carving as first-class child
  artifacts; cross-run artifact dedup/support; semantic hypothesis generation
  from findings; smarter fragment scoring when multiple joins match; adaptive
  budgets from classification/artifact complexity.

### 10.8 Detailed changelog

See `CHANGELOG.md` 0.5.0 entry for the full file-level change list and test
summary.
