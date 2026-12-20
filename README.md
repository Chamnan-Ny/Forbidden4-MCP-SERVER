# CTF Hunter MCP

An autonomous, evidence-driven **CTF Jeopardy flag hunter** for OpenCode and
DeepSeek Flash. It is a fresh MCP server built for this workspace; it does not
wrap or duplicate the old `ctf-jeopardy` server.

The server owns the solving loop:

```text
ANALYZE -> PLAN -> EXECUTE -> OBSERVE -> VERIFY -> ADAPT -> REPEAT
```

It performs real file analysis, decoding, cryptography, forensics, stego
extraction, scoped web probes, static reverse engineering, pwn triage, OSINT
indicator collection, and flag verification. Specialist work (Ghidra
decompilation, x64dbg Windows dynamic analysis, Active Directory, large
security-tool workflows, graph queries) is delegated to the connected MCP
servers through OpenCode.

**v0.6.0 hardens the knowledge layer**: a URL/content-hash write-up registry
with enforced dedupe and pruning, tracked ingestion jobs with owner/progress,
one-time automatic registry backfill, a hybrid keyword + local logistic-model
auto-category classifier, a retrieval-quality benchmark, generated tool
catalog/docs audits, and a curated `core` tool profile. See `CHANGELOG.md`.

**v0.5.0 adds a persistent multi-stage investigation engine**: an artifact
graph with safe nested-archive extraction, ranked hypotheses with evidence,
cross-artifact clue correlation, fragmented/multi-file flag reconstruction,
obfuscated/escaped flag decoders with transform provenance, failure analysis
with alternative techniques, checkpoint/resume, and reproducible JSON/Markdown
exports. See `docs/ARCHITECTURE.md` and `docs/AUDIT_ARTEX_COMPARISON.md`.

**The v0.7 agent capability layer adds**: a structured skill manager (metadata,
hierarchical levels, dependencies/cycles, validation, dynamic activation,
weak-skill analysis), a real tool capability inventory with alternatives and
resource-aware adaptive budgets, capability-aware model routing/fallback with
outcome telemetry, metadata-filtered knowledge retrieval, and an isolated
33-case evaluation framework (15 core cases including a hard tier plus 18
frontier-tier cases, including two multi-hop cross-artifact chains) across all
categories plus hybrid/unknown/multi-stage cases with failure analysis and
reports. Multi-stage
solving adds evidence-driven adaptive replanning waves (`full_power=true`
escalates budget + waves), intermediate-secret tracking, and derived-artifact
rescanning. Trusted analyzer binaries run in the disposable solver image by
default (`CTF_HUNTER_ANALYZER_SANDBOX=auto|strict|off`), and
`CTF_HUNTER_TOOL_PROFILE=deferred` exposes a compact ~103-tool surface with a
`call_deferred_tool` gateway for the long tail (`lite` exposes a 46-tool
workflow surface plus the same gateway). The skill corpus was expanded
with 173 researched frontier/unusual-technique workflows: 96 adapted from
public MIT/Apache-2.0 Agent Skills repositories plus 77 original syntheses from
official documentation, standards, and security research outside GitHub
(including 12 new web-exploitation workflows for OAuth PKCE/mix-up, SAML XSW,
CRLF response splitting, PHP filter-chain LFI, NoSQL operator injection,
server-side prototype pollution, postMessage origin confusion, DNS-rebinding
SSRF, cookie tossing/session fixation, multipart parser confusion, HTTP
parameter pollution/verb tampering, and SSTI engine fingerprinting;
`docs/SKILL_RESEARCH_UPGRADE.md`). All are ingested into the live knowledge
database, and
typed cross-stage state/proof tracking is available via `record_stage_state` /
`list_stage_state`; `attack_tree_plan` ranks the hypothesis/proof frontier and
steers adaptive waves (independent frontier branches also execute in bounded
parallel), while `verify_flag` runs an independent evidence review
(re-hashing artifact refs/offsets and flagging description-only leaks) plus an
optional model-assisted second opinion disabled by default
(`CTF_HUNTER_MODEL_REVIEW_ENABLED=false`). Generic solvers include
`crypto.lcg_truncated` (lattice CVP for truncated LCG streams),
`reverse.stack_vm` (symbolic stack-machine bytecode solving),
`reverse.crypto_chain_oracle` (five-phase RSA/Wiener/LFSR/subset-sum/AES
inversion), `misc.split_flag_assembly` (comment/decoded split flags),
`osint.artifact_clue_assembly` (archive/EXIF/OCR clue assembly),
`forensics.ooxml_kdf_pipeline` (OOXML/email/LNK KDF + AEAD triage),
and filename/wordlist-derived steghide extraction; `web.recon` follows
same-origin redirects and links, discovers JS endpoints, scans response
headers, and accepts scoped self-signed HTTPS lab targets. Placeholder or
redacted flag-like samples are held as low-confidence candidates instead of
stopping the solver. See
`docs/SKILL_MANAGER.md`, `docs/AGENT_CAPABILITIES.md`, and `docs/EVALUATION.md`.

> **Flag honesty:** a regex hit is a candidate. `strong_candidate` means it was
> recovered from challenge bytes and matches the format. Only an official CTFd
> response can produce `verified`.

## What is installed and connected

`opencode mcp list` currently reports:

```text
✓ adstrike    connected     53 tools   Active Directory attack framework
✓ ctf-hunter  connected    319 tools   autonomous orchestrator + investigation engine + skill/eval/model layer + specialist proxy
✓ ghidra-mcp  connected     77 tools   live Ghidra 12.2 bridge
✓ hexstrike   connected    150 tools   security-tool automation
✓ neo4j       connected      3 tools   official Neo4j MCP
```

**Optional specialist:** x64dbg Automate under Wine is installed but not
registered by default. It is Windows-PE-only and must not break the Linux MCP
stack. Enable it only when needed with
`/root/ctf-hunter-integrations/x64dbg/opencode.optional.json` and
`start-stack.sh`.
```

The Ghidra bridge is connected to a running Ghidra project with `/bin/ls`
imported and 536 functions. Neo4j 5.26.33 is running with APOC, and the
knowledge graph has been written and queried successfully.

See [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md) for versions, commands, test
evidence, and the two integrations that are intentionally absent.

## Architecture

```text
OpenCode / DeepSeek Flash
   │
   ├── ctf-hunter (this server)
   │     ├── runtime.py          process singleton: settings + DB + manager
   │     ├── orchestrator.py     async background engine, budgets, retries
   │     ├── planner.py          technique selection + hypotheses + routing
   │     ├── classifier.py       8-category evidence scoring
   │     ├── flags.py            recursive decoding + flag detection
   │     ├── verification.py     format/evidence scoring + CTFd
   │     ├── workspace.py        safe import, hashing, archive extraction
   │     ├── db.py               SQLite persistence (runs/steps/findings)
   │     ├── knowledge.py        local stats + optional Neo4j graph sync
   │     ├── writeup.py          Markdown report
   │     └── techniques/         40 real techniques across 8 categories
   │
   ├── ghidra-mcp   static decompilation / xrefs
   ├── x64dbg       Windows PE dynamic analysis (Wine + relay)
   ├── adstrike     Active Directory (authorized labs only)
   ├── hexstrike    security tool automation (authorized targets only)
   └── neo4j        graph knowledge queries
```

The server deliberately does **not** embed a generic MCP client. OpenCode is
the MCP host; specialist tools stay in their native servers, and the hunter
returns explicit handoffs with the evidence and next action.

## Quick start

Fresh checkout:

```bash
cd /root/ctf-hunter-mcp
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e '.[dev]'
```

Run the server (stdio; normally started by the MCP host):

```bash
source .venv/bin/activate
python -m ctf_hunter_mcp
```

The `dev` extra is only needed to run the tests; the server itself needs the
base dependencies. Docker images for the solver and browser sandboxes are
optional for the basic server and required for `run_solver` /
`browser_automation`; see `docker/` for the build scripts.

The OpenCode configuration is global at
`~/.config/opencode/opencode.json`. It registers `ctf-hunter`, `ghidra-mcp`,
`adstrike`, `neo4j`, and `hexstrike`. The project-level
`/root/opencode.json` loads this repository's `AGENTS.md`.

```bash
opencode mcp list
```

### Typical OpenCode request

> Here is a CTF challenge and its file. Solve it, find the flag, and write it up.

The model then calls:

1. `submit_challenge`
2. `analyze_challenge`
3. `start_autonomous_solve`
4. `get_solving_status` until the engine stops
5. `verify_flag` / `generate_writeup`
6. specialist tools via `list_specialists`, `search_specialist_tools`, and
   `call_specialist_tool` when a handoff is relevant

## Autonomous engine

Each run persists:

- selected technique plan and strategy;
- every technique, status, duration, output, error, and attempt;
- derived files from archive/carve/extraction;
- findings, clues, candidates, and verification history;
- external MCP handoffs;
- a final Markdown report.

It uses:

- parallel initial recon (`triage.files`, `scan.raw`, `scan.strings`);
- async execution with per-technique timeouts;
- a bounded time/technique budget;
- identical-failure deduplication across runs;
- one retry for transient technique failures;
- file-report caching by SHA-256;
- cooperative stop requests;
- Neo4j sync at the end of a run;
- `stop_on_strong_candidate` to stop unnecessary work.

Default budgets are in `.env.example`; every run can override them.

## Techniques

- **Recon:** file inventory, raw flag scan, strings, archive unpack, embedded
  signature carving, exiftool metadata, binwalk.
- **Crypto:** recursive encodings, single-byte XOR, classical ciphers, RSA
  trial/Fermat/Pollard/Wiener, hash lookup, JWT.
- **Forensics:** tshark pcap triage and HTTP object export, memory/disk strings,
  logs, git history, cross-source UTC timeline/identity attribution, and
  identity+event-time key forging for sealed blobs.
- **Stego:** image LSB bit planes, WAV LSB, PNG chunks, appended data, zsteg,
  steghide, zbar.
- **Web:** scope-locked recon of high-value paths, JS/comments/forms, API
  surface, conservative SQLi/LFI/SSTI/cmdi probes.
- **Reverse:** ELF/PE headers/symbols/strings, Python source/bytecode, string
  transforms, GhidraMCP handoff.
- **Pwn:** ELF mitigations, cyclic offsets, seccomp allow-list decoding,
  remote-libc base/dynsym/gadget profiling with a build-id cache, heap
  choreography simulation, seccomp-safe ORW/SROP chain building, crash
  triage, and Docker sandbox handoff.
- **OSINT:** indicators, DNS/WHOIS, optional authenticated GitHub search.
- **Geolocation:** EXIF/GPS + sun heading, Khmer OCR with rectification, OSM
  tower/road/water corridor matching, Esri satellite mosaics, reverse-image
  search, and coordinate flag formatting. See [docs/GEOLOCATION.md](docs/GEOLOCATION.md).
- **Misc:** broad encoding sweep, Brainfuck/Ook, structured-data secrets,
  archive metadata.
- **Custom solvers:** `run_solver` executes AI-written Python or bash inside
  Docker. `/challenge` holds the workspace read-only; `/work` is writable.
  The compact default image includes pwntools, z3, angr, pycryptodome,
  requests, capstone, ropper, gdb, nmap, Node, YARA/capa, pypykatz/dissect,
  OCR/stego/forensics/analyzer tooling, oletools/pylnk3, pypdf/openpyxl/
  python-docx/pikepdf, mutagen/soundfile, and wasmtime/wabt. Optional profile
  images add heavy toolchains: `blockchain` (web3/Foundry/solc), `mobile`
  (Java/jadx, .NET/ILSpy, Mono, Frida), `audio` (faster-whisper with Whisper
  models mounted from `$CTF_HUNTER_CACHE_DIR/whisper` at `/opt/whisper`),
  `forensics` (OpenCV/SciPy/matplotlib), `sage` (SageMath + QEMU), and `full`.
  `profile="auto"` (default) detects imports/commands and selects the matching
  image. Build the 3.65 GB compact base with `docker/solver/build.sh`; optional
  profiles via `docker/solver/build.sh <profile>` (built sizes: blockchain
  4.06 GB, mobile 4.49 GB, audio 3.98 GB, forensics 4.05 GB, sage 6.74 GB;
  `full` union target also defined). `docker/solver/fetch-whisper-models.sh`
  populates the host Whisper cache. Network is per call:
  `none` (default), `bridge`, or `host` for an authorized local target.
- **Browser automation:** `browser_automation` runs Playwright + Chromium in
  Docker for JavaScript apps, login flows, cookies, forms, uploads, DOM
  inspection, and screenshots. The challenge target is exposed as
  `CHALLENGE_TARGET`; use `network="host"` for a local target or `"bridge"` for
  an external one. Artifacts are saved under the challenge's `browser/` folder.

## Live cryptographic oracles

- `service_classify` speaks first for request-driven desks (no banner), then
  classifies ECDH confirmation oracles, AES-ECB oracles, generic JSON services,
  and HTTP/proxy fallbacks.
- `probe_target(..., send_first=true)` reads the opening line and free
  `help`/`status` without spending the note quota.
- `target_health` detects an expired or banned instance behind an HTTP 400/404
  fallback and returns an exponential backoff instead of burning connections.
- `ecdh_oracle_attack` drives a live ECDH desk end to end: parse the curve,
  search the fixed confirmation tag, build small-order invalid-curve points
  with Sage, recover `d mod r`, CRT the static key, and `settle`.
- `tag_search` isolates a keyed confirmation hash with order-2 known plaintext,
  a local wordlist, or hashcat-style masks.
- `crypto-ecdh-confirmation-oracle` is the executable live-target skill
  (`requires: [target]`, `network: true`).
- A service-settled flag is detected automatically in `run_solver`, `run_skill`,
  and `ecdh_oracle_attack`; `verify_service_flag` also accepts a raw transcript
  and extracts the acceptance object.

For network-only challenges with no attachments, `challenge_lead_search` builds
queries from the name/description and searches public GitHub and Sourcegraph.
Results are untrusted leads, never executable code.

## Pwn recon pipeline

- `pwn_plan` combines pwn triage, seccomp decoding, and multi-query retrieval to
  surface the techniques generic search misses (unknown remote libc, heap
  struct overlap, ORW under seccomp).
- `pwn_seccomp` decodes a BPF allow-list from `seccomp-tools`, raw `bpf_hex`, or
  a binary scan, names every allowed syscall, and recommends ORW/SROP/
  sendfile/shellcode.
- `pwn_libc_profile` finds the real remote libc base from any leak, parses the
  in-memory ELF/dynsym, resolves `environ`/`system`/`_IO_*`, scans gadgets, and
  records main's saved return address. Profiles are cached by build id under
  `~/.local/share/ctf-hunter-mcp/libc_profiles/`; `pwn_libc_cache(leak=...)`
  reuses a cached build when the leak low bits match.
- `pwn_heap_sim` models tcache, fastbins, unsorted splitting, and top
  consolidation for a malloc/free sequence and prints adjacent address deltas.
- `pwn_heap_replay` runs the real binary with an `LD_PRELOAD` malloc/free logger
  and returns the actual allocation order, live chunks, and adjacent deltas, so
  the simulator can be checked against the target.
- `pwn_orw_chain` builds a seccomp-safe open/read/write chain with gadget
  fallbacks (`pop rsi; pop r15; ret`, `xchg rdx, rax; ret`, `syscall; ret`).
- `pwn_crash_triage` runs an exploit with a SIGSEGV/SIGSYS handler and explains
  raw gadget offsets, null returns, seccomp kills, and heap corruption. Both
  local-run tools default `auto_libc=True`, mounting the host glibc/loader when
  the solver image is older than the challenge requires.
- `record_artifact_recovery` stores a flag read from the target's own file as
  strong evidence (never as platform-verified).

`pwn_py` exposes pwntools (`ELF`, `ROP`, `SigreturnFrame`, `asm`, `shellcraft`)
plus the recon helpers, so one scratchpad call can drive the loop. Full usage
and examples are in [docs/PWN_RECON.md](docs/PWN_RECON.md).

## Photo geolocation

`geo_*` tools turn the server into a map-backed image OSINT workstation:

- `geo_scene_report` — EXIF, OCR, optional VLM/reverse-image search, and
  formatted coordinate candidates. Without API keys, reverse image uses a
  Playwright Google Lens upload fallback.
- `geo_ocr` — perspective-rectified Tesseract OCR with automatic Khmer
  language-pack bootstrap.
- `geo_corridor_scan` — rank transmission towers near trunk roads near
  waterways; the key signature for pylon/canal photos.
- `geo_tile_mosaic` / `geo_streetview` / `geo_mapillary` — visual confirmation.
- `geo_format_flag` / `geo_parse_flag` — `AICA{lat,lon}` formatting and range
  checks.

Full setup, provider keys, workflow, and limitations are in
[docs/GEOLOCATION.md](docs/GEOLOCATION.md). The autonomous engine runs
`osint.image_geolocation` on image attachments, and the reusable technique is
`knowledge/playbooks/photo-geolocation-powerline-canal.json`.

## Timeline, leads, decoys, and sealed blobs

- `reconstruct_timeline` parses JSON chat exports, rendered HTML, CDN/access
  logs, and EXIF, normalizes every author's local offset to UTC, joins handles
  to CDN UIDs/IPs/user agents/files, and ranks likely leakers and event times.
- `attribute_identity` resolves a handle from a UID, IP, user agent, file, or
  event.
- `discover_challenge_leads` scans the challenge folder for write-ups, READMEs,
  and manifests and stores them as **untrusted leads**. `submit_challenge`
  performs this scan automatically for attachment source folders;
  `analyze_challenge` includes leads and decoys.
- `scan_decoys` extracts embedded "stop analyzing / the flag is X" claims and
  fake flags. `verify_flag` rejects them unless an official platform accepts
  the exact value.
- `forge_key_candidates` builds identity+UTC-event-time material with every
  common separator (including `|`), hash/encoding transform, and stream-cipher
  layout. `key_search_ledger` reports missing separators/hash modes/ciphers so
  a search cannot silently skip the winning combination.
- `check_flag_platform` probes the configured CTFd and refuses placeholder/local
  verification challenges.

## Playbook memory and RAG

`knowledge/playbooks/*.json` stores curated solution recipes;
`knowledge/playbooks/imported/` stores playbooks derived from public
write-ups; `knowledge/writeups/*.md` stores prose machine/CTF notes and
`knowledge/writeups/imported/` holds the derived companion write-ups. All are
indexed in SQLite FTS5 (with a LIKE fallback) under
`~/.local/share/ctf-hunter-mcp/knowledge.db`.

- `analyze_challenge`, `generate_solving_strategy`, and the autonomous run
  strategy automatically retrieve the top matching playbooks/write-ups as
  `retrieved_playbooks`. Old flags and flag-like hashes are redacted from the
  snippets so RAG teaches technique, not answers.
- `search_playbooks` searches the index directly; `search_knowledge` returns
  the same material plus category/status counts. Retrieval uses FTS5 plus a
  hybrid concept/metadata/validation/recency reranker. With
  `multi_query=true`, a cross-category fallback and alternate query views
  expand the tail, and every result carries a `match_explanation`.
- `retrieve_playbooks` returns full phases for a challenge description with the
  same multi-query option.
- `record_attempt_feedback` / `technique_feedback_stats` track challenge-level
  technique outcomes. Successful attempts give a small ranking bonus, failures
  a smaller penalty; neither changes playbook validation status.
- `get_related_techniques`, `suggest_related_techniques`,
  `link_technique_relation`, and `rebuild_technique_relations` maintain the
  technique relationship graph used for retrieval expansion.
- `knowledge_quality_report` reports validation mix, stale records, duplicate
  groups, relation/attempt counts, and source yield.
- `run_playbook_step` renders `{target}`, `{binary}`, `{username}`, etc. and is a
  dry run unless `confirm=true`; with confirmation it runs the command/code
  through the Docker solver or browser.
- `record_playbook_outcome` / `record_execution` update success/failure counts.
- `list_pending_reviews` / `resolve_pending_review` handle merge conflicts
  against validated records. `list_playbook_versions` / 
  `restore_playbook_version` retain and restore JSON revisions.
- `ingest_playbook`, `ingest_writeup`, and `index_knowledge` add new material.
- `ingest_github_repository` imports a local checkout or shallow-clones a
  GitHub repository, including Markdown, notebooks, PDF, and HTML write-ups. It
  validates each record, preserves repository/path/commit/author/license and
  page/section references, redacts flags/credentials, deduplicates by source and
  technique fingerprint, and checkpoints progress. `refresh=true` fetches the
  latest commit before processing; `include_release_assets=true` also imports
  PDF/HTML release assets. A GitHub tree URL (`.../tree/main/writeups`) is
  scoped to that folder automatically.
- `ingest_pdf`, `ingest_html`, and `ingest_document` import one local file or
  public URL with automatic format detection. `ingest_local_folder` batch
  imports a directory. `get_ingestion_status` reports document formats and
  checkpoints; `reprocess_source` forces a configured source to re-extract.
- `ingest_github_account` discovers likely CTF/write-up repositories for an
  account and imports them with the same resumable pipeline.
- `github_ingestion_status` summarizes reports, checkpoints, tracked files,
  rejected files, and recent errors.
- `add_ingestion_source`, `list_ingestion_sources`,
  `remove_ingestion_source`, and `sync_ingestion_sources` maintain a persistent
  source registry with incremental sync and a concurrency lock.
- `learn_from_solve` captures a platform-verified solve as flag-free,
  partially verified technique playbooks and links them to the challenge.
- Extracted snippets get a static parse check (Python `compile`, `bash -n`);
  `sandbox_validate_playbook(confirm=true)` optionally runs one snippet in
  networkless Docker. Nothing is executed on the host. See
  [GITHUB_INGESTION.md](docs/GITHUB_INGESTION.md).

```bash
# Curated/legacy material:
.venv/bin/python scripts/ingest_knowledge.py
# optionally include generated reports:
.venv/bin/python scripts/ingest_knowledge.py --reports

# Public write-up batches:
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/writeups --limit 50
.venv/bin/python scripts/ingest_github_writeups.py \
  --repo /path/to/ctf-skills --mode technique --limit 100
# Discover an account's CTF repositories and fetch updates before importing:
.venv/bin/python scripts/ingest_github_writeups.py \
  --account hax1ng --max-repos 20 --limit-per-repo 5 --refresh

# Persistent sources and incremental scheduled sync:
.venv/bin/python scripts/ingest_github_writeups.py \
  --add-source https://github.com/owner/repo --limit 20
.venv/bin/python scripts/ingest_github_writeups.py --sync-sources --refresh
```

Do not store live flags in playbooks. The goal is technique retrieval, not
answer lookup.

PDF and HTML are ingested directly:

```bash
# One local document or public URL (format auto-detected):
# ingest_document(source="/path/writeup.pdf", category="web")
# ingest_document(source="https://example.com/writeup.html", category="web")

# Format-specific helpers:
# ingest_pdf(path="/path/writeup.pdf", category="web")
# ingest_html(path="https://example.com/writeup.html", category="web")

# Batch local folder:
# ingest_local_folder(folder="/path/to/writeups", category="web", limit=50)
```

PDF text extraction uses Poppler (`pdftohtml`/`pdftotext`) with a `pypdf`
fallback. Scanned PDFs are detected; if `tesseract` and `pdftoppm` are installed,
OCR runs automatically (bounded to 10 pages). Without OCR the report states
`ocr_required` instead of creating empty playbooks. See
[DOCUMENT_INGESTION.md](docs/DOCUMENT_INGESTION.md).

The old one-file converter remains available for manual use:

```bash
.venv/bin/python scripts/import_pdf_writeup.py writeup.pdf --category web
```

Full tool reference: [docs/TOOLS.md](docs/TOOLS.md). Specialist registry:
[docs/SPECIALISTS.md](docs/SPECIALISTS.md). IDA setup when licensed:
[docs/IDA_SETUP.md](docs/IDA_SETUP.md).

## Verification and reports

A local CTFd instance is configured at `http://127.0.0.1:8001` in `.env` for
live verification testing. Replace `CTF_HUNTER_CTFD_URL` and
`CTF_HUNTER_CTFD_TOKEN` with your event's CTFd before using it on a real
platform. `CTF_HUNTER_CTFD_AUTO_SUBMIT` is deliberately `false`; explicit
`confirm=true` is required for a submission.

`verify_flag` checks the challenge's custom regex (or built-in CTF formats),
rejects values that appear only in embedded decoys, and scores evidence from:

- candidate provenance and method;
- findings recorded from external tools;
- direct byte-offset matches in attachment files;
- description/hints (weak only).

Statuses:

| Status | Meaning |
| --- | --- |
| `verified` | Official platform accepted it. |
| `strong_candidate` | Valid format + artifact-level evidence. |
| `candidate` | Valid/plausible format, weak evidence. |
| `rejected` | Invalid format or platform rejection. |

Reports are written to `reports/<challenge-id>-<name>.md` with a banner,
timeline, findings, candidates, verification history, handoffs, and
reproducibility notes.

## Security model

- Network access is **off by default**; enable per run with `allow_network`.
- Active web tools (`web_fuzz`, `sqlmap_scan`, `ssti_probe`) require
  `allow_network=true` **and** a URL that matches the challenge target. Metadata
  and link-local addresses are always refused. See `src/ctf_hunter_mcp/scope.py`.
- Web requests are locked to the target netloc submitted with the challenge;
  cross-host redirects are blocked.
- SSTI command-execution payloads are opt-in (`exploit=true`); the default probe
  only sends arithmetic markers.
- Binary execution is **off by default**; enable with `allow_execution`.
  It runs only in Docker with `--network none`, `--read-only`, memory/CPU/PID
  limits, and a temporary `/tmp`.
- Skill steps run in the sandbox. If Docker is unavailable the step fails; host
  fallback requires `CTF_HUNTER_SKILL_HOST_FALLBACK=true`.
- Host-side child processes receive a minimal environment. `CTFD_TOKEN`,
  `GITHUB_TOKEN`, `NEO4J_PASSWORD`, provider keys, and MCP tokens are never
  forwarded (`src/ctf_hunter_mcp/envsafe.py`).
- Attachment imports are restricted to the workspace, Downloads, Desktop, and
  `/mnt/hgfs/CTF` by default (`CTF_HUNTER_IMPORT_ROOTS`).
- Archive extraction rejects absolute paths and `..` traversal, and enforces
  member-count and decompressed-size caps on zip, tar, and gzip by bytes
  written, not by header metadata.
- Flags and credentials are not sent to Neo4j; candidates are stored by SHA-256
  hash, prefix, status, and confidence.
- The server never executes downloaded GitHub code.

## Tests

```bash
cd /root/ctf-hunter-mcp
.venv/bin/python -m pytest
```

The suite sets `CTF_HUNTER_SKILL_HOST_FALLBACK=true` because the test
environment has no Docker; production defaults to refusing that fallback.

The test suite covers:

- flag formats, recursive encodings, classification across all categories;
- attachment import boundaries;
- checksec + cyclic patterns;
- weak vs. strong verification;
- CTFd mock acceptance and verified status;
- generated crypto/XOR/stego/pcap/web/archive/Brainfuck/RSA challenges;
- live web injection probes (SQLi, LFI, SSTI);
- background solve + status + write-up;
- target-scope enforcement, credential-free child environments, sandbox
  fallback refusal, and decompression-bomb limits (`test_security_boundaries.py`);
- atomic run admission, campaign-scoped stages, restart recovery, sealed
  technique contexts, and phase-1 budget enforcement (`test_reliability_gaps.py`);
- the custom Docker solver reading `/challenge` and running pwntools/z3/angr;
- the Playwright browser image rendering a page and writing a screenshot;
- a real MCP stdio handshake and tool call.

Specialist orchestration can rank tools, infer common arguments from the
challenge, and call several sequentially under a total time budget
(`orchestrate_specialists`, dry run by default). Successful results are cached
in memory for `specialist_cache_ttl_seconds` to avoid duplicate calls.

A repeatable retrieval benchmark (`scripts/benchmark_retrieval.py`) compares
exact FTS, hybrid single-query, and multi-query RRF on 20 labelled queries. On
the 42,271-document index the current run measured Recall@5 0.85 → 0.90,
Recall@10 0.90 → 1.00, and MRR 0.727 → 0.776, with mean latency about
8 ms → 57 ms. Results are stored in
`reports/retrieval-benchmark.json`; methodology and measured results are in
[docs/RETRIEVAL_BENCHMARK.md](docs/RETRIEVAL_BENCHMARK.md).

The specialist MCPs were also tested live: CTF-MCP 184 tools, Steganography
MCP 128, Open ReverseLab 131, LotusMCP 24, PCAP 63, OpenOSINT 20, and osint-mcp
15. Their tools are discoverable and callable through the central proxy.
VolPilot is installed but remains `missing_env` until `CTF_HUNTER_VOL_IMAGE`
is set. Ghidra 12.2, HexStrike 150 tools, Neo4j, AdStrike, and the CTFd verifier
were tested separately.

## Data locations

| Path | Contents |
| --- | --- |
| `challenges/` | per-challenge attachments, extracted files, evidence |
| `reports/` | Markdown write-ups |
| `~/.local/share/ctf-hunter-mcp/hunter.db` | SQLite state |
| `~/.local/share/ctf-hunter-mcp/libc_profiles/` | cached remote libc images/profiles by build id |
| `~/.cache/ctf-hunter-mcp/` | cache |
| `/root/ctf-hunter-integrations/` | specialist MCP installs |

## Known limitations

- **IDA Pro MCP is license-blocked.** IDA Free explicitly does not include
  idalib or IDA MCP. The official Hex-Rays IDA MCP server is the successor when
  a licensed IDA 9.4+ becomes available; the exact handoff is in
  [docs/IDA_SETUP.md](docs/IDA_SETUP.md). GhidraMCP already covers static
  decompilation on this host.
- **x64dbg under Wine is optional** and not registered by default. It debugs
  Windows PE targets in the Wine prefix, not native Linux ELF binaries. Use
  GDB/pwntools/HexStrike for native Linux work.
- AdStrike's 53 tools are connected but AD operations require an authorized
  domain controller and credentials; no AD lab is present.
- HexStrike reports 60/127 external tools available on this host; unavailable
  tools fail honestly instead of pretending.
- Ghidra's GUI/bridge must be running for live decompilation. The project is
  currently open with `/bin/ls`; see the integration guide to start another.
- The engine is a deterministic autonomous executor plus evidence router. LLM
  reasoning remains in OpenCode/DeepSeek; the server does not call an external
  model.
- **Geolocation provider keys are optional.** Reverse image search needs
  `GOOGLE_VISION_API_KEY` or `BING_SEARCH_KEY`; Street View needs
  `GOOGLE_MAPS_API_KEY`; Mapillary needs `MAPILLARY_TOKEN`. Without keys the
  tools return `configured: false` and the browser fallback reports captchas.
- **Khmer OCR is noisy.** Crop and rectify the sign; at least ~30 px character
  height is needed. Treat OCR as a hint and verify words on the map.

## Repository layout

```text
ctf-hunter-mcp/
├── src/ctf_hunter_mcp/
│   ├── techniques/       43 real techniques
│   ├── orchestrator.py   async engine + background manager
│   ├── tools.py          MCP tool surface
│   └── ...
├── tests/                generated challenges + stdio test
├── docker/sandbox/       execution sandbox image
├── scripts/              doctor + stack helpers
├── docs/                 architecture, integrations, tool reference
├── reports/
└── challenges/
```
