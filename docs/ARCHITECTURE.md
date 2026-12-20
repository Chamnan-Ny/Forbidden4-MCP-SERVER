# Architecture

## Design goals

1. **Actually execute techniques.** No "run this command yourself" placeholders.
   When built-in techniques are insufficient, `run_solver` executes AI-written
   Python/bash in a Docker sandbox so the loop continues with a custom script.
2. **Evidence over guesses.** A match is a candidate until artifact evidence
   and, where possible, platform acceptance agree.
3. **Do not duplicate specialist MCPs.** Ghidra, IDA, x64dbg, AdStrike,
   HexStrike, and Neo4j stay in their own servers. The hunter orchestrates local
   work, executes custom solvers, and returns precise handoffs when a specialist
   is genuinely required.
4. **Bounded autonomy.** Every run has time, technique, execution, and network
   limits, and can be stopped cooperatively.
5. **Persist everything.** A crash or restart must not erase the investigation.

## Process model

`server.py` starts one `MCPServer` over stdio and imports `tools.py`, which
registers the MCP tool surface. `runtime.py` lazily creates:

- `Settings` (environment + `.env`);
- `Database` (SQLite, WAL);
- `SolveManager` (background threads + `SolveEngine`).

`SolveManager` marks any `running` rows from a previous process as
`interrupted` on startup, and `Database.claim_run` claims the single active
run slot atomically (a partial unique index on `runs`). A background solve is a
daemon thread running `asyncio.run(engine.run(...))`. Synchronous workflow calls
run the same engine in the calling thread.

Campaigns are different: their worker thread, socket, and stop event are
process-local and cannot resume. On the first campaign API call after a restart,
`recover_interrupted_campaigns` marks unreachable `running` campaigns
`interrupted`, so no row is left permanently "running" with no way to stop it.
Stage identity is `UNIQUE(campaign_id, stage_index)`, which keeps the history of
a second campaign on the same challenge separate from the first.

## Timeline, identity, and sealed-blob key search

`timeline.py` is a dependency-light forensic bridge:

- parses JSON chat exports, rendered HTML, CDN/access logs, and EXIF;
- normalizes every author-local offset to UTC;
- merges/deduplicates events and builds an identity graph
  (`handle ↔ cdn_uid ↔ client_ip ↔ user_agent ↔ file`);
- ranks leak/upload events and emits the exact UTC event time.

`leads.py` discovers sibling write-ups/READMEs/manifests and extracts decoys
from analyst notes, HTML comments, and instruction lines. Leads are untrusted
findings; decoys are stored separately and rejected by the verifier.

`keyforge.py` turns an attributed identity and event time into key material with
every common separator, hash/encoding transform, and stream-cipher layout.
`SearchLedger` persists coverage under
`<workspace>/evidence/key_search_ledger.json` and reports untested separators,
hash modes, and ciphers.

The MCP tools `reconstruct_timeline`, `attribute_identity`,
`discover_challenge_leads`, `scan_decoys`, `forge_key_candidates`, and
`key_search_ledger` expose these modules. The built-in techniques
`forensics.timeline_correlation` and `crypto.identity_time_keyforge` use the
same code in the autonomous loop.

## Custom solver sandbox

`run_solver` is the general execution layer for purpose-built scripts:

- image: `ctf-hunter-solver:latest` (compact default: pwntools, z3, angr,
  pycryptodome, requests, capstone, ropper, gdb, nmap, Node, YARA/capa,
  pypykatz/dissect, OCR/stego/forensics tooling, oletools/pylnk3,
  pypdf/openpyxl/python-docx/pikepdf, mutagen/soundfile, wasmtime/wabt).
  Optional profile tags `:blockchain` (web3/Foundry/solc), `:mobile`
  (Java/jadx, .NET/ILSpy, Mono, Frida), `:audio` (faster-whisper; Whisper
  models mounted at `/opt/whisper` from the host cache), `:forensics`
  (OpenCV/SciPy/matplotlib), `:sage` (SageMath + QEMU), `:full` (all);
  `run_solver(profile="auto")` auto-selects one based on code signals.
  Build the compact default with `docker/solver/build.sh` and optional profiles
  with `docker/solver/build.sh blockchain mobile audio forensics sage full`;
  Whisper weights are mounted read-only from `$CTF_HUNTER_CACHE_DIR/whisper`;
- challenge workspace mounted read-only at `/challenge`;
- per-run directory mounted writable at `/work`;
- read-only container root, tmpfs `/tmp`, dropped capabilities,
  `no-new-privileges`, memory/CPU/PID limits;
- `network="none"` by default, with `bridge` and `host` available per call;
- stdout/stderr, exit code, duration, and run metadata persisted under
  `challenges/<slug>/solver/<run_id>/`;
- flag candidates and clues from the output are recorded automatically.

This is what lets the model move from "use a specialist" to "write the missing
solver, run it, inspect the result, and iterate."

## Playbook memory (RAG)

`playbooks.py` stores structured JSON playbooks and chunked Markdown write-ups
in `knowledge.db`. Search uses SQLite FTS5 when available and falls back to
LIKE. The planner calls `search()` with challenge text, category, signals, and
attachment names; the top matches are returned as `retrieved_playbooks`.
Outcomes are stored in the `outcomes` table and update each playbook's
success/failure counts. Playbook steps are templates; execution requires
`confirm=true` and goes through the existing Docker solver/browser sandbox.

`ingestion.py` is the public-write-up pipeline. It accepts the eight-category
schema (`web_exploitation`, `binary_exploitation`, etc.), maps it to the
internal retrieval categories, converts `phases` into executable `steps`, and
preserves `source` and `verification` objects on the playbook. Markdown is
parsed as untrusted data; the importer never executes repository code. It
extracts only commands/code that the source actually shows, redacts flags,
credentials, private keys, and target IPs, rejects index/link-only pages, and
requires provenance. Challenge write-ups become `challenge` playbooks;
handbook H2 sections become `technique` playbooks. Checkpoints live under
`<data_dir>/ingestion/checkpoints/`; imported JSON lives under
`knowledge/playbooks/imported/`, with derived companion Markdown under
`knowledge/writeups/imported/<category>/<repo>/`.

Verification is deliberately separate from execution success:
`imported`/`unverified` material can be used for RAG, but `verified` requires
`tested=true` plus evidence from an independent reproduction. See
[KNOWLEDGE_INGESTION.md](KNOWLEDGE_INGESTION.md).

RAG is driven by the challenge description, classification signals, and
attachment names. Prior findings are included when a strategy is rebuilt, and
the autonomous loop performs a focused lookup after every technique result. New
findings/clues are added to the query and the top playbooks/write-ups are
persisted in run progress as `knowledge_hints`, visible through
`get_solving_status`. Flag candidate values are excluded from these queries.

`record_finding` and `analyze_tool_results` also return `related_knowledge`
immediately. Findings themselves are stored in SQLite/Neo4j and are not indexed
as playbooks. The loop surfaces new technique material but does not silently
inject arbitrary new plan steps; the agent can use the hints to choose the next
authorized technique.

### Multi-query retrieval and feedback

`PlaybookStore.search` remains the fast baseline: FTS5/BM25 candidates are
reranked by concept overlap, title overlap, validation status, recency, and
prior playbook outcomes. `search_multi` keeps the primary query authoritative
for the top results, adds a cross-category fallback for the same query, then
appends alternate query views fused with weighted reciprocal rank fusion
(k=60). Duplicate document ids are removed and every result can carry
`matched_queries`, `rrf_score`, and `match_explanation`.

`retrieve_for_challenge` builds query views from the description,
classification signals, attachment names, and non-flag findings. The planner
uses the multi-query path for playbooks; the fast path remains available with
`multi_query=false`.

`attempt_feedback` records challenge-level outcomes separately from playbook
validation. A row stores the challenge/run, technique/playbook, category,
status, success, verified-flag marker, duration, attempt count, tools,
retrieved ids, and redacted evidence. Successful and platform-verified attempts
give a small ranking bonus (capped at 0.035/0.02); failures subtract at most
0.015. These signals never promote a playbook to `verified`.

`technique_relations` stores directed `related`, `prerequisite`, `follow_up`,
and `alternative` links with reason and confidence. `rebuild_relations` creates
automatic `related` links from shared concept signatures inside a category and
skips pairs that are nearly identical. Retrieval appends a few related
techniques to the tail with an explicit explanation.

`scripts/benchmark_retrieval.py` measures exact FTS, hybrid single-query, and
multi-query RRF with Recall@5/10, MRR, duplicate rate, and latency over a fixed
labelled query set. `knowledge_quality_report` reports validation mix, stale
records, duplicate groups, pending reviews, relation/attempt counts, and source
yield.

## Multi-format document ingestion

`documents.py` is the format layer. It never executes document content and
returns a normalized Markdown-like stream plus extraction metadata:

- **PDF**: `pypdf` validates the file, detects encryption, and provides a text
  fallback. Poppler `pdftohtml` is preferred for structure because its XML
  exposes font family and size, which are used to detect headings and
  monospace/code blocks. `pdftotext -layout` is the fallback. A page marker
  (`<!-- ctfhunter-page:N -->`) is inserted before each page so steps can carry
  a `source_page` reference.
- **HTML**: BeautifulSoup with `html.parser` removes scripts, styles, forms,
  navigation, sidebars, ads, related-content blocks, and footers. It selects
  the largest `article`/`main`/post-content node, preserves heading order,
  paragraphs, lists, tables, links, images/alt text, and `<pre><code>` blocks.
- **Scanned PDFs**: if meaningful text is missing, the extractor checks for
  `pdftoppm` and `tesseract`. OCR is bounded to 10 pages at 150 DPI and records
  `ocr.used`/`ocr.pages`. Without OCR, the report marks the document
  `ocr_required` instead of creating an empty playbook.
- **Downloads**: public URLs are fetched with a timeout, byte cap, HTTP error
  handling, content-type sniffing, and magic-byte extension correction. Files
  live in a temporary directory that is removed after processing.

The existing Markdown extractor consumes the normalized stream. A shared
`document_context` carries `page_map`, heading anchors, document hash, format,
confidence, links, images, and warnings. `_section_steps` records each step's
line, which is converted into `source_page`, `source_section`, and
`source_anchor`. These fields are preserved by `normalize_playbook`, merge, and
revision snapshots.

Repository ingestion includes `.pdf`, `.html`, and `.htm` alongside Markdown
and notebooks, subject to `max_document_mb` and `max_document_pages`. Checkpoint
entries include the original SHA-256, format, and status; unchanged documents
are skipped. URL and single-file ingestion reuse the same repository engine
through a temporary staging directory, so validation, deduplication, review,
trust protection, and FTS indexing remain identical. Configured sources can be
repositories, accounts, URLs, files, or folders; `reprocess_source` resets the
checkpoint for re-extraction.

## Browser sandbox

`browser_automation` runs Playwright + Chromium in `ctf-hunter-browser:latest`:

- challenge workspace mounted read-only at `/challenge`;
- writable `/work` for screenshots, downloads, and extracted data;
- `--shm-size=1g`, read-only root, tmpfs `/tmp`, dropped capabilities,
  `no-new-privileges`, memory/CPU/PID limits;
- `CHALLENGE_TARGET` and `CHALLENGE_ID` injected into the container;
- network `host` (local target), `bridge` (external), or `none`;
- HTML/text output is scanned for flag candidates; files are recorded as
  artifacts under `challenges/<slug>/browser/<run_id>/`.

`browser_kit.py` is installed at `/opt/browser_kit.py` and provides
`launch()`/`page_for()` with the required `--no-sandbox` and
`--disable-dev-shm-usage` flags.

## Run lifecycle

```text
submit_challenge
  -> create challenge id + workspace + attachment hashes
analyze_challenge
  -> file inventory -> classification -> strategy
start_autonomous_solve
  -> create run -> background thread
       -> classify
       -> build plan from registry, category, history, budget
       -> parallel initial recon
       -> sequential adaptive techniques
            execute in worker thread with timeout
            persist step + findings + candidates + derived files
            verify candidates
            stop on verified/strong (configurable)
       -> final status + write-up + Neo4j sync + knowledge stats
```

Statuses: `solved`, `candidate_found`, `exhausted`, `stopped`, `failed`,
`interrupted`.

## Technique contract

```python
@register(id="crypto.rsa", title="...", categories=["crypto"], priority=90)
def run(ctx: TechniqueContext) -> TechniqueResult: ...
```

`TechniqueContext` provides safe attachment access, candidate/finding
persistence, recursive flag scanning, artifact storage, and a no-shell
subprocess helper with a hard timeout and output cap.

A technique result contains a status, bounded output, candidates, findings,
clues, derived files, and an optional external handoff.

## Planner scoring

Base score is technique priority. The planner adds:

- primary category match;
- secondary category match;
- `all` category match;
- historical successes from SQLite knowledge;
- penalties for failures, cost, and unavailable network/execution.

`always=True` techniques cover file triage, raw scanning, strings, decoding,
and OSINT indicators. A fallback set of high-priority techniques from other
categories prevents a misclassification from dead-ending the run.

## Verification

`verification.verify` computes:

- format known/valid from the challenge regex or built-in flag patterns;
- evidence references from candidates, findings, and direct attachment bytes;
- challenge-text hits (weak, never enough for strong);
- official platform status if submitted.

`strong_candidate` requires a valid format **and** non-text evidence. Only
`correct`/`already_solved` from CTFd yields `verified`.

## Persistence schema

| Table | Purpose |
| --- | --- |
| `challenges` | challenge metadata, target, regex, platform id |
| `attachments` | copied file names, hashes, sizes, kinds |
| `classifications` | category history |
| `runs` | budget, status, progress, result, stop flag |
| `steps` | each technique attempt, status, output, duration |
| `findings` | files, clues, pcap/git/web/XOR/hash findings |
| `candidates` | deduplicated flag values + evidence + status |
| `verifications` | format/evidence/platform history |
| `knowledge` | technique success/failure statistics |
| `cache` | SHA-keyed file reports |

## Concurrency and failure handling

- Initial `triage.files`, `scan.raw`, `scan.strings` run concurrently with an
  `asyncio.Semaphore`.
- Each technique runs via `asyncio.to_thread` under
  `technique_timeout_seconds`.
- SQLite uses WAL and per-operation connections; `INSERT OR IGNORE` plus merge
  avoids duplicate-candidate races between parallel techniques.
- Failed techniques are retried once unless the error is "not installed".
- A dedup key of technique + target + attachment SHA-256 is stored in `steps`;
  identical failures are skipped on later runs unless
  `resume_failed_techniques=true`.
- Derived files are carried forward into `ctx.all_files()` for later
  techniques (for example archive -> stego -> flag scan).

## Knowledge graph

Local SQLite knowledge is always available. If `CTF_HUNTER_NEO4J_URI` and a
password are configured, `sync_challenge` MERGEs:

- `(:Challenge)-[:HAS_CATEGORY]->(:Category)`
- `(:Challenge)-[:USED]->(:Technique)`
- `(:Challenge)-[:HAS_FINDING]->(:Finding)`
- `(:Challenge)-[:HAS_CANDIDATE]->(:Candidate)`

Candidates are stored as SHA-256 hashes, prefix, status, and confidence, not
raw flag values. `search_ctf_knowledge` queries local technique stats and the
graph.

## Central specialist proxy

The project now embeds a **small MCP client hub** for eight CTF specialist
servers. This is an intentional change from the earlier "OpenCode only" design:

- all eight use stdio and live in isolated venvs/build dirs;
- the main server connects lazily, lists tools, and caches metadata;
- only six proxy tools are exposed to OpenCode, so ~550 specialist tools do not
  flood the agent catalog;
- `search_specialist_tools` and `recommend_specialists` handle discovery;
- `call_specialist_tool` forwards arguments/results unchanged;
- failures are isolated per specialist and reported as `missing_env`, `error`,
  or `disabled`;
- `config/specialists.json` contains commands, not secrets; credentials come
  from `.env`/process environment.

Ghidra, x64dbg, AdStrike, HexStrike, and Neo4j remain separate OpenCode servers
where configured. See [SPECIALISTS.md](SPECIALISTS.md).

### Administrator-pinned specialist profiles (v0.5)

`CTF_HUNTER_SPECIALIST_PROFILE_FILE` points at an optional JSON file owned by
the administrator. A profile entry is authoritative for that specialist's
`command`, `args`, `env`, `env_from`, `cwd`, `enabled`, `startup_timeout`, and
`call_timeout`; it is re-applied after `reload_config()`. Profile env entries
are validated per key: credential-style names (`*_KEY`, `*_TOKEN`, `*_PASSWORD`,
`*_SECRET`) and `CTF_HUNTER_*` names are refused, and a malformed or unsafe
profile disables the specialist and surfaces `status="profile_error"` instead
of silently falling back to the config command. This is the direct analog of
ARTEX's runner-owned MCP profiles.

## Agent capability layer (v0.7)

`skill_manager.py`, `capabilities.py`, `model_router.py`, and `evaluation.py`
add the orchestration/quality layer around the existing planner and solver:

```mermaid
flowchart TB
  C[Challenge + evidence] --> CL[Classifier]
  CL --> SM[SkillManager: validate/activate/deps/hierarchy]
  CL --> MR[ModelRouter: requirements -> primary + fallbacks]
  C --> RB[Adaptive budget + resource snapshot]
  SM --> CM[CapabilityManager: tool inventory/alternatives]
  SM --> PL[Planner / build_plan]
  MR --> PL
  RB --> PL
  PL --> INV[Investigation engine + SolveEngine]
  INV --> DB[(SQLite: investigation + skills + model_outcomes)]
  DB --> EV[EvaluationEngine: 33-case dataset + metrics]
  EV --> WR[reports/evaluation-*.json/.md + weak skills]
  WR -.-> SM
```

- **Skill Manager:** structured metadata (`version`, `level`, `depends_on`,
  `references`, `evaluation_status`), validation (instructions, duplicates,
  cycles, broken references, missing tools with alternatives), dependency
  closure, hierarchical views, dynamic multi-category activation with evidence
  terms, and weak-skill recommendations from run telemetry.
- **Capability/Resource Manager:** real binary/Python module inventory with
  cached version probes, alternative maps and install guidance, host resource
  snapshot, and complexity/artifact/resource-aware budget recommendations.
- **Model Router:** configurable provider/model profiles, task requirement
  vectors by category/complexity/context, capability/context/cost/outcome
  scoring, declared fallback chains, and persisted outcome/token telemetry.
  Model calls remain owned by the MCP host; the router is advisory and honest
  about `configured: false`.
- **Attack-tree planner:** `attack_tree.py` + `attack_tree_plan` rank
  parent/child hypotheses with evidence scores, block descendants of refuted
  nodes, expose verified stage-state proof gates, generate synthetic seed
  branches when empty, and feed evidence-backed branches into adaptive waves.
- **Independent verification reviewer:** `verify()` re-checks attachment hashes
  and candidate byte offsets, separates artifact/derived/platform evidence from
  description/hint leaks, and emits `independent_review` verdicts/followup
  events without relying on model voting.
- **Evaluation Engine:** local 33-case dataset (15 core including hard tier +
  18 frontier-tier domain and multi-hop cases) across all categories plus
  hybrid/unknown/multi-stage, with optional `--allow-network` opt-in, per-case
  metrics (recovery, classification, skill/technique selection, stage
  completion, evidence quality, tool efficiency, failure analysis, recovery
  probe), JSON/Markdown reports and baseline comparison.
- **Artifact-chain solvers:** `reverse.crypto_chain_oracle` (Fermat RSA +
  Wiener + Berlekamp-Massey LFSR + MITM subset-sum + SHA-256/AES-CBC chain),
  `misc.split_flag_assembly` (comment/base64/hex split flags),
  `osint.artifact_clue_assembly` (archive text + EXIF UserComment/GPS + OCR
  calendar/signage + vendor table assembly), `forensics.ooxml_kdf_pipeline`
  (OOXML macro/email/LNK clue extraction + HKDF-SHA256/AES-GCM decrypt), and
  filename/wordlist-derived `stego.steghide` plus SHA-512 wordlist/template
  `crypto.hash_lookup`. Fragment reconstruction now rejects HTML/comment and
  JSON/CSS attribute artifacts, and analyzer sandbox path rewriting is
  single-pass so files directly under `/tmp` are not double-prefixed.
- **Metadata-filtered retrieval:** `PlaybookStore.search`, `search_multi`,
  `retrieve_for_challenge`, and MCP search tools accept structured `filters`
  over difficulty, architecture, protections, required tools, source type,
  verified status, technique, tags, and validation level.

See `docs/SKILL_MANAGER.md`, `docs/AGENT_CAPABILITIES.md`, and
`docs/EVALUATION.md`.

### Adaptive multi-stage solve waves (v0.7+)

`SolveEngine` reserves budget for evidence-driven replanning waves (default 1,
configurable `CTF_HUNTER_ADAPTIVE_WAVES`, or 3 with
`start_autonomous_solve(full_power=true)`). After the initial plan completes:
derived files from techniques are registered as investigation artifacts,
`bootstrap(scan=true)` extracts/scans nested content, clue/intermediate secrets
are harvested and correlated, existing strong evidence-backed candidates are
recognized, and `build_plan(..., evidence_terms=..., exclude_ids=attempted)`
activates new skills from accumulated non-flag evidence (clues, findings,
hypotheses, intermediate secrets, correlations) while skipping already-attempted
techniques. Each wave/technique persists checkpoints and adaptive-wave progress.

Retrieval speed: `PlaybookStore` uses process-level per-field search caching
keyed to DB/WAL stamps (invalidated on writes), SQLite cache/mmap pragmas, a
schema-init cache, and `search_multi(fast=True)` / `retrieve_for_challenge(fast=True)`
for planner lookups (primary query only when results exist), with full
multi-query behavior still available for explicit retrieval tools/benchmarks.

### Analyzer isolation and deferred tool profile (v0.7+)

- `analyzer_sandbox.py` runs trusted analyzer binaries inside the disposable
  solver image (`--read-only`, dropped caps, `--network none` by default,
  workspace/inputs mounted read-only under `/tmp/ctfin*` and explicit output
  directories read-write under `/tmp/ctfout*`). Policy:
  `CTF_HUNTER_ANALYZER_SANDBOX=auto` (default; host fallback only if Docker or
  the image binary is missing), `strict` (never host), or `off` (legacy).
  Integrated with `TechniqueContext.run_command` (tshark, file/readelf/objdump,
  git, zsteg, zbarimg, steghide, binwalk, exiftool, fls), pcap/TLS/disk/registry
  helpers, document PDF tools, Volatility 3, and `pwn_ops` static analyzers.
  Counters/policy are exposed at `get_server_status().isolation`.
- `CTF_HUNTER_TOOL_PROFILE=deferred` advertises only the 102 curated core tools
  plus `call_deferred_tool` (103 visible); the other 216 tools are removed from
  the initial MCP list but remain searchable (`deferred: true`) and invokable
  through the validated gateway. Explicit hide patterns/internal tools stay
  unreachable. `CTF_HUNTER_TOOL_PROFILE=lite` exposes a focused 45-tool workflow
  set plus the same gateway (46 visible), with the rest also deferred. Sandbox
  path rewriting is single-pass (files directly under `/tmp` are mapped once
  rather than double-prefixed).
- Independent attack-tree frontier branches execute in bounded parallel inside
  adaptive waves; optional model-assisted verification review is gated by
  `CTF_HUNTER_MODEL_REVIEW_ENABLED` and remains advisory (never a vote or
  auto-accept).
- New generic technique coverage from real-artifact replay:
  `crypto.aes_seed_oracle` (nested known-plaintext AES seed brute force +
  PKCS#7 decrypt), `stego.indexed_palette_mask` (concatenated PNG stream
  split, palette-index mask noise filtering, multi-scale OCR, 4-char chunk digit
  ordering), `crypto.lcg_truncated` (LLL+CVP recovery from high-bit-truncated
  LCG readings with SHA-256 state keystream decryption), `reverse.stack_vm`
  (ELF `.rodata` stack-machine bytecode parsing + Z3 symbol solving),
  `reverse.crypto_chain_oracle` (RSA/Wiener/LFSR/subset-sum/AES chain),
  `misc.split_flag_assembly`, `osint.artifact_clue_assembly`,
  `forensics.ooxml_kdf_pipeline`, derived-passphrase `stego.steghide`, and
  SHA-512 wordlist/template `crypto.hash_lookup`, plus signal-aware planner
  boosts (including esolang character-density detection), placeholder/redacted
  flag filtering, and classifier plural/pwn-filename hints.
- 12 additional official-documentation web-exploitation skills cover OAuth
  PKCE/mix-up, SAML XSW, CRLF response splitting, PHP filter-chain LFI, NoSQL
  operator injection, server-side prototype pollution, postMessage origin
  confusion, DNS-rebinding SSRF, cookie tossing/session fixation, multipart
  parser confusion, HTTP parameter pollution/verb tampering, and SSTI engine
  fingerprinting (77 documentation syntheses total; 173 researched skills).

## Persistent investigation engine (v0.5)

`investigation.py` adds a resumable, evidence-first artifact graph on top of the
existing run engine. It is additive: when disabled or when a call fails, the
autonomous engine still works.

```mermaid
flowchart LR
  A[attachments] -->|bootstrap| B[(artifacts)]
  B -->|extracted_from| C[nested archive members]
  C -->|extracted_from| B
  B -->|shares_* correlation| D[(artifact_edges)]
  B -->|scan status + evidence| E[(findings / candidates)]
  F[(hypotheses)] -->|supported / refuted / confirmed| E
  E -->|note_technique_result| F
  G[(investigation_events)] -->|bootstrap, checkpoint, resume, failures| H[resume_state / failure_analysis / export]
  H -->|next_actions| I[run_technique / scan / bootstrap / verify]
```

### Data model

| Table | Purpose |
| --- | --- |
| `artifacts` | Every attachment and safely extracted nested member: path, SHA-256, size, kind/MIME, parent, relation, depth, `scan_status`, scan and fingerprint metadata. Unique `(challenge_id, path)`. |
| `artifact_edges` | Parent → child `extracted_from` edges and cross-artifact `shares_<clue-kind>` correlation edges. |
| `hypotheses` | Ranked investigative hypotheses seeded from the classifier, `planner.HYPOTHESES`, and artifact kinds; each carries status (`open`, `supported`, `refuted`, `confirmed`), confidence, evidence refs, and linked technique IDs. |
| `investigation_events` | Append-only audit trail: bootstrap, extraction, scans, fragments, correlation, hypothesis updates, technique results, verifications, checkpoints, resume requests, failure analysis. |

The tables are created idempotently by the existing `SCHEMA` script; no manual
migration is required for existing databases.

### Multi-stage workflow

1. **Bootstrap** (`investigation_bootstrap`, also called at the start of every
   autonomous run and from `analyze_challenge` without scanning): index
   decoy/prompt-injection claims from text attachments *before* scanning;
   register artifacts; fingerprint kind/MIME/entropy/embedded signatures/archive
   listing; extract nested ZIP/TAR/GZIP members with `safe_extract` up to
   `CTF_HUNTER_INVESTIGATION_MAX_DEPTH`/`MAX_ARTIFACTS`; link parent → child
   edges; seed hypotheses.
2. **Scan** (`investigation_scan_artifacts`): scan `discovered`/`error`
   artifacts with the challenge regex plus `CTF_HUNTER_FLAG_PATTERNS`; record
   transform history and artifact evidence (`type="artifact"`) on candidates;
   verify each candidate; then reconstruct fragmented flags across text
   artifacts (`reconstruct_fragments`).
3. **Reconstruct/Create fragments** (`investigation_reconstruct_fragments`,
   `reconstruct_flag_fragments`): parse `PREFIX{part`, `part}`, and part-line
   tokens, then deterministically join bounded permutations/subsets and accept
   only values that fully match a flag pattern.
4. **Correlate** (`investigation_correlate`): extract URLs/IPs/domains/emails/
   hashes/JWTs/usernames per artifact, find values shared by ≥2 artifacts,
   store `correlation:<kind>` findings and `shares_*` edges.
5. **Rank and persist** (`list_hypotheses`, `add_hypothesis`,
   `update_hypothesis`, `rank_hypotheses`): rank by confidence, non-seed
   evidence count, supported/confirmed status, and whether linked techniques
   remain untried. One candidate promotes at most the two strongest hypotheses.
6. **Revisit** (`investigation_overlooked_evidence`, `investigation_next_actions`,
   `investigation_failure_analysis`, `run_technique`): surface unscanned
   artifacts, unextracted archives, unreviewed embedded signatures, untested
   hypotheses, weak candidates, and classified failed steps
   (`timeout`, `missing_dependency`, `authorization_or_network_boundary`,
   `bad_input_or_format`, `execution_error`) with alternative registered
   techniques. `run_technique` executes one registered local technique
   synchronously with explicit network/execution opt-ins, seals the context on
   timeout, persists candidates/findings/hypotheses, and returns next actions.
7. **Checkpoint/resume** (`investigation_resume_state`,
   `start_autonomous_solve(resume=true)`): every autonomous run writes
   `checkpoint` events; resume skips techniques that already completed
   successfully on the same dedup key (`steps.dedup_key`, status `ok`), while
   existing dead-end rules still skip failed evidence. Interrupted runs are
   recovered on startup as before.
8. **Export** (`investigation_export`): writes reproducible
   `evidence/investigation.json` and `reports/investigation-<challenge_id>.md`
   containing the graph, hypotheses, failure analysis, next actions, runs, and
   manual steps.

### Flag detection upgrades

`flags.py` now supports configurable extra patterns (challenge regex +
`CTF_HUNTER_FLAG_PATTERNS`), zero-width/full-width normalization, `\x`/`\u`/
octal escape decoding, HTML-entity/ROT47/reverse decoding, explicit
`transform_history` provenance on every candidate, UTF-8 + UTF-16 + raw byte
passes, streaming scans for large files (default threshold 48 MiB, 32 MiB
chunks with 1 MiB overlap), and bounded multi-file fragment reconstruction.
Decoy heuristics in `leads.py` require explicit instruction language after
stripping flag-shaped substrings, so legitimate artifacts containing words
such as `analyst`, `triage`, or `flag` are no longer misclassified as decoys.
