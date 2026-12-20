# MCP tool reference

All tools are registered on the `ctf-hunter` server (319 tools; `_skill_status`
is internal and hidden by default). Set
`CTF_HUNTER_TOOL_PROFILE=core` for the curated ~102-tool orchestration,
knowledge, ingestion, specialist, and execution surface; set
`CTF_HUNTER_TOOL_PROFILE=deferred` to keep that surface plus
`call_deferred_tool` (103 visible), hiding the long tail (216 tools) from the
initial MCP tool list while keeping it searchable via `search_tool_catalog`
and callable through the gateway. `CTF_HUNTER_TOOL_PROFILE=lite` exposes a
focused 45-tool workflow surface plus the same gateway (46 visible).
`CTF_HUNTER_HIDE_TOOLS` /
`CTF_HUNTER_HIDE_TOOL_PATTERNS` trim further. Names below are exact. Errors
return `{"ok": false, "error": {"code", "message", "hint"}}`.

## Skill manager, capabilities, model routing, and evaluation

| Tool | Purpose |
| --- | --- |
| `skill_manager_status` | Structured skill registry overview, level/category counts, dependency edges, and metadata sample. |
| `skill_validate` | Validate skill instructions, metadata, version/level, references, dependencies/cycles, duplicates, and missing tools with alternatives. |
| `skill_activate` | Dynamically rank and activate relevant skills for a challenge (multi-category + evidence terms), including dependency closure and missing-tool penalties. |
| `skill_dependencies` | Resolve a skill's transitive dependency order with cycle/missing detection. |
| `skill_hierarchy` | Group skills by category and level (`category`, `technique`, `advanced`) with dependency edges. |
| `skill_weaknesses` | Identify failing/weak skills from telemetry with improvement recommendations. |
| `tool_capabilities` | Inventory available/missing binaries and Python modules with paths, versions, categories, operations, and alternatives. |
| `tool_alternatives` | Return available/unavailable alternatives + install guidance for one tool or all missing tools. |
| `install_tool` | Dry-run plan or explicitly approved, allow-listed package install (`approve=true` + `CTF_HUNTER_ALLOW_TOOL_INSTALL=true`), argv-only, re-verified and recorded. |
| `resource_status` | CPU, load, memory, disk, active-run, and Docker availability snapshot. |
| `adaptive_budget` | Recommend solve budgets from classification complexity, artifact count, and current resources. |
| `model_router_status` | Configured model profiles, capabilities, context windows, costs, fallbacks, and recorded outcome stats. |
| `route_model` | Choose a primary model profile + fallback chain for task type/complexity/category/context. |
| `benchmark_model_profiles` | Call configured OpenAI-compatible, Anthropic-compatible, or Ollama endpoints on local deterministic CTF tasks; measures accuracy/latency/tokens/cost, exercises fallback, records outcomes. |
| `record_model_outcome` | Persist profile success/token/duration outcomes used by adaptive routing. |
| `evaluation_cases` | List the authorized local evaluation dataset cases and metrics definition. |
| `run_evaluation_suite` | Run the isolated evaluation suite in a subprocess and return aggregate metrics, failures, and weak skills. |
| `evaluation_report` | Read the latest or specified evaluation report JSON from `reports/`. |

## Investigation engine (v0.5)

| Tool | Purpose |
| --- | --- |
| `investigation_bootstrap` | Register artifacts, fingerprint and safely extract nested archives, optionally scan, and seed hypotheses. Idempotent and bounded by `CTF_HUNTER_INVESTIGATION_MAX_DEPTH`/`MAX_ARTIFACTS`. |
| `investigation_status` | Coverage summary, artifact list, ranked hypotheses, next actions, recent events; `include_graph=true` adds the graph. |
| `investigation_artifact_graph` | Nodes, `extracted_from`/`shares_*` edges, roots, children, and coverage stats. |
| `investigation_scan_artifacts` | Scan unscanned/errored artifacts with challenge + extra flag patterns, verify candidates, and auto-run fragment reconstruction. |
| `investigation_reconstruct_fragments` | Reassemble split flags across text artifacts already in the workspace. |
| `reconstruct_flag_fragments` | Reassemble a flag from arbitrary text fragments passed directly. |
| `investigation_correlate` | Find shared URLs/IPs/domains/emails/hashes/JWTs/usernames across artifacts; persists correlation findings and graph edges. |
| `list_hypotheses` | List hypotheses filtered by status, ranked by evidence and linked techniques. |
| `add_hypothesis` | Add a hypothesis with confidence, evidence refs, and linked technique IDs (deduped by title). |
| `update_hypothesis` | Set status (`open`/`supported`/`refuted`/`confirmed`), confidence, evidence, or a note. |
| `rank_hypotheses` | Rank open (or all) hypotheses with `rank_score`. |
| `investigation_overlooked_evidence` | Surface unscanned artifacts, unextracted archives, embedded-signature gaps, untested hypotheses, and weak candidates. |
| `investigation_next_actions` | Prioritized tool calls derived from overlooked evidence, failures, and open hypotheses. |
| `investigation_failure_analysis` | Classify failed/timeout steps and propose alternative registered techniques. |
| `investigation_resume_state` | Persisted checkpoint state, completed/failed techniques, pending artifacts, open hypotheses, and resume instructions. |
| `investigation_export` | Write reproducible `investigation.json` and Markdown report (graph, hypotheses, failures, actions, steps). |
| `record_intermediate_secret` | Record a non-final intermediate secret (password/key/token/url/path/username/partial_flag/artifact/other) for multi-stage tracking without treating it as a flag. |
| `list_intermediate_secrets` | List recorded intermediate secrets for a challenge, optionally filtered by kind. |
| `record_stage_state` | Record/update typed cross-stage state (`scope`/`credential`/`key`/`token`/`cookie`/`artifact`/`path`/`session`/`capability`/`finding`/`hypothesis`/`proof`/`note`/`other`) with source, stage, status, confidence, proof, and metadata; `verified` requires proof. |
| `list_stage_state` | List typed cross-stage state filtered by kind/stage/status with per-challenge summary counts. |
| `attack_tree_plan` | Build the ranked attack-tree frontier from parent/child hypotheses and verified stage-state proofs; returns frontier branches, proof gates, next branch, and recommended action. |
| `run_technique` | Execute one registered local technique synchronously with explicit `allow_network`/`allow_execution` opt-ins; seals context on timeout and updates hypotheses/evidence. |

## Status and routing

| Tool | Purpose |
| --- | --- |
| `get_server_status` | Health, DB/workspace paths, active runs, technique count, safety defaults, catalog drift/registry/deferred counts, analyzer-sandbox isolation stats, and deprecated aliases. |
| `search_tool_catalog` | Search the live MCP registration (including deferred hidden tools) by name/description; returns compact summaries, `deferred`/`invoke_with`, deprecation flags, and `replaced_by`. |
| `call_deferred_tool` | Invoke a tool hidden by `CTF_HUNTER_TOOL_PROFILE=deferred` or `lite` with its validated keyword arguments; explicit hide patterns/internal tools remain unreachable. |
| `integrations_status` | Probes Ghidra/HexStrike/Neo4j/AdStrike/local binaries; never fakes availability. |
| `route_external_mcp` | Recommended specialist MCP + exact next actions for a category/signals. |
| `list_specialists` | List connected/configured specialist servers and tool counts; `refresh=true` initializes all. |
| `specialist_health` | Start/check one specialist or all. |
| `refresh_specialist_registry` | Reconnect and rebuild the central tool cache. |
| `search_specialist_tools` | Search ~550 specialist tools by keyword/category/server. |
| `call_specialist_tool` | Invoke a specialist tool through its original MCP server. |
| `recommend_specialists` | Rank specialists by category and cached registry. |
| `orchestrate_specialists` | Rank tools, infer safe arguments, and invoke up to `max_tools` sequentially; dry run by default. |
| `specialist_cache_stats` | Show fresh/expired entries in the in-memory specialist result cache. |
| `clear_specialist_cache` | Drop cached specialist results. |
| `stop_specialist` | Stop one live specialist process to free RAM; it restarts on demand. |

## Challenge lifecycle

| Tool | Purpose |
| --- | --- |
| `submit_challenge` | Create workspace, import files, store description/hints/target/flag regex/platform ID. |
| `list_challenges` | Recent sessions. |
| `get_challenge` | Metadata, attachments, classification, runs, candidates. |
| `delete_challenge` | Delete DB records and workspace (safe path check). |
| `set_challenge_category` | Correct category. |
| `set_challenge_platform_id` | Attach/change the numeric CTFd challenge ID for verification. |

## Analysis

| Tool | Purpose |
| --- | --- |
| `inspect_challenge_files` | Parallel-safe inventory: hashes, MIME, entropy, strings, embedded signatures, archive listings, flags. |
| `inspect_challenge_file` | Inspect one path with recursive flag scan. |
| `classify_challenge` | 8-category scoring, secondary categories, complexity, signals. |
| `analyze_challenge` | Inventory + classify + local lead scan + UTC timeline + strategy in one non-blocking call. |
| `generate_solving_strategy` | Ranked hypotheses, planned techniques, external MCP routes, budget, stored leads/decoys. |
| `reconstruct_timeline` | Normalize mixed-offset chat/log/EXIF timestamps to UTC, merge events, build the identity graph, and rank likely leakers/event times. |
| `attribute_identity` | Look up handles linked to a CDN UID, IP, user agent, file, or event; returns matching timeline evidence. |
| `discover_challenge_leads` | Scan the workspace and extra folders for write-ups/READMEs/manifests; stores them as untrusted leads and can ingest them. |
| `scan_decoys` | Extract embedded "stop analyzing / the flag is X" claims and fake flags; verifier rejects them by default. |
| `challenge_fingerprint` | Build a feature query from binary/VM signals, strings, file kinds, and category; retrieve matching techniques. |
| `rsa_attack` | RSA attacks: small-e, Fermat, Pollard p-1/rho, Wiener, common modulus, Hastad. |
| `xor_crack` | Repeating-key XOR recovery with key-length ranking and plaintext scoring. |
| `hash_extend` | MD5/SHA-1/SHA-256 length-extension forging. |
| `aes_crypt` | AES ECB/CBC/CTR/CFB/OFB encrypt/decrypt, PKCS#7, and ECB analysis. |
| `lcg_recover` | Recover LCG modulus/multiplier/increment and predict outputs. |
| `classical_crack` | Caesar/affine/Vigenere/rail-fence/Atbash/ROT47 solving and ranking. |
| `ecdsa_nonce_reuse` | Recover an ECDSA/DSA private key from a reused or known nonce. |
| `rsa_batch_gcd` | Factor RSA moduli that share a prime and decrypt matching ciphertexts. |
| `gopher_url` | Build percent-encoded gopher:// SSRF payloads. |
| `ws_probe` | Connect to a WebSocket, send messages, and capture replies. |
| `php_filter_chain` | Generate an LFI-to-RCE PHP filter chain for arbitrary code. |
| `hash_crack` | Crack raw hashes with John the Ripper. |
| `crack_file` | Extract and crack zip/rar/7z/PDF/office/KeePass passwords, then extract. |
| `payload_library` | Curated web payloads by category and search term. |
| `web_fuzz` | ffuf path/parameter fuzzing with status/length filters. Requires `allow_network=true` and a URL matching the challenge target. |
| `sqlmap_scan` | Batch sqlmap detection and database/table/dump actions. Same scope gate; `dump` also needs `allow_network=true`. |
| `ssti_probe` | Arithmetic detection; command-execution payloads only with `exploit=true`. Same scope gate. |
| `js_analyze` | Endpoints, secrets, JWTs, source maps, and flags from JS bundles. |
| `decompile_managed` | jadx/javap, ilspycmd, pycdc, and wasm2wat decompilation. |
| `wasm_triage` | WAT conversion, imports/exports, strings, and flag scan. |
| `unpack_binary` | UPX detection/unpacking and PyInstaller hints. |
| `binary_buildinfo` | Compiler, Go modules, build ID, and packer markers. |
| `pyinstaller_extract` | Extract a PyInstaller CArchive/PYZ and decompile scripts. |
| `one_gadget` | One-gadget execve offsets in a libc. |
| `web3_rpc` / `web3_info` / `web3_contract` / `web3_decode_calldata` | Ethereum JSON-RPC, contract/storage, and calldata inspection. |
| `disk_triage` | SleuthKit partitions, recursive file listing, and text extraction. |
| `disk_extract` | Extract one inode from a disk image with icat. |
| `evtx_triage` | Parse .evtx logs, filter event IDs, and scan for flags. |
| `registry_triage` | RegRipper highlights for registry hives. |
| `browser_triage` | Chromium/Firefox history, downloads, cookies, and flags. |
| `email_triage` | .eml headers, body, URLs, attachments, and flags. |
| `document_triage` | PDF/Office text, metadata, macros, embedded files, and flags. |
| `sqlite_triage` | Arbitrary SQLite tables, schemas, row previews, and flags. |
| `lnk_triage` | Windows .lnk target, arguments, timestamps, and volume metadata. |
| `prefetch_triage` | Windows Prefetch executable, run count, timestamps, files, volumes. |
| `usb_hid_decode` | Decode USB HID keyboard traffic from a pcap. |
| `pcap_tls_decrypt` | Decrypt TLS with a keylog and export HTTP objects. |
| `image_layers` | RGB bit planes, channel/HSV isolation, XOR diff, optional OCR. |
| `audio_spectrogram` | Render WAV/audio as a spectrogram image. |
| `stegseek_crack` | Crack steghide passphrases and extract the payload. |
| `dtmf_decode` | Decode DTMF keypad tones from an audio file. |
| `sstv_decode` | Decode SSTV images from WAV/MP3 and OCR the frames. |
| `memory_triage` | Volatility 3 plugin runs on a memory image. |
| `readiness_report` | Check binaries, modules, wordlists, Khmer OCR, toolkit, and solver image. |
| `mt19937_clone` | Clone Python MT19937 from 624 outputs and predict the next draws. |
| `http_session_start` | Open a stateful HTTP session that keeps cookies and headers across calls. |
| `http_request` | Send one request through a stateful session, including multipart uploads. |
| `http_parallel` | Send independent requests concurrently for discovery, fuzzing, and race probes. |
| `http_session_list` / `http_session_close` | Inspect or close live HTTP sessions. |
| `barcode_decode` | Decode QR codes and barcodes from an image with zbarimg. |
| `jwt_inspect` | Decode JWT header/claims, check expiry, and flag weak settings. |
| `jwt_crack` | Recover weak HS256/384/512 JWT secrets from a wordlist. |
| `jwt_forge` | Forge `alg=none` and HMAC JWT variants from an existing token. |
| `khmer_decode` | Khmer-only OCR + transliteration + Cambodian slang lookup for neon signs and wall messages. |
| `khmer_transliterate` | Transliterate Khmer text and return uppercase no-space flag candidates. |
| `khmer_lexicon` | Browse the built-in Khmer CTF/slang/place lexicon. |

## Forensic artifacts (pcap / pyc / PRNG / stego)

| Tool | Purpose |
| --- | --- |
| `pcap_triage` | Export HTTP objects, hash/type them, cluster DNS labels, extract DHCP hostnames/TLS SNI, and return a host timeline. |
| `decode_dns_exfil` | Reassemble `NNN-` indexed labels (base32/base32hex/hex/base64url/base36), dedupe retransmits, parse `h-`/`e-` markers, verify CRC32/count, and try zlib/gzip/bz2/xz/zip plus XOR keys. |
| `unpack_python_loader` | Detect Python 3.7–3.13 pyc magic, inspect constants, unpack hashed-XOR+zlib stages from sibling files, and disassemble with the matching interpreter. Runs in a disposable worker so malformed marshal data cannot crash the server. |
| `recover_prng_seed` | Brute-force `random.seed(int)` from a base32/base64/hex label; configurable draw sequence (e.g. salt then nonce) and time window. |
| `stego_palette_sampler` | Sample explicit points or a grid, classify neighborhoods against 2–4 palette colors, or read channel LSBs; `preset="krorma"` reproduces the 128-point rotated catalogue sampler. |
| `kdf_search` | Compose named inputs (`hex:`, `text:`, `file:`, `hostname`), permute up to four, hash (sha256/sha1/md5/blake2b), and test direct/SHA-256-counter-XOR/repeating-XOR against a magic/regex/CRC/sha256 verifier. Supports a nonce prefix. |
| `record_step` | Persist a manual analysis step so the write-up shows a real timeline without an autonomous run. |
| `attach_evidence` | Attach a file/member/row/offset to an existing candidate; the write-up renders an Evidence Chain. |
| `forensics_autotriage` | One call: pcap triage -> top DNS cluster decode -> ZIP object extraction -> contained `.pyc` stages, with next actions. |
| `forensics_help` | List the artifact-first tools and recommended order. |

## Autonomous solving

| Tool | Purpose |
| --- | --- |
| `start_autonomous_solve` | Start the async engine in the background (or synchronously with `background=false`). Pass `resume=true` to skip completed techniques, `adaptive=true` for resource-aware budgets, or `full_power=true` for escalated budgets + multiple evidence-driven adaptive waves (derived-artifact rescan, fragment/correlation refresh, new skill activation). |
| `get_solving_status` | Persisted run, steps, candidates, evidence summary, handoffs, live `knowledge_hints`, write-up path. |
| `stop_autonomous_solve` | Cooperative stop request. |
| `execute_ctf_workflow` | Blocking bounded solve for scripts/short challenges. |
| `run_solver` | Run AI-written Python/bash in Docker with /challenge read-only and /work writable; compact default image plus optional `profile` images (blockchain/mobile/audio/forensics/sage/full; auto-detected by default); network none/bridge/host. |
| `browser_automation` | Run Playwright Chromium in Docker for JS apps, login flows, cookies, forms, uploads, DOM inspection, and screenshots; CHALLENGE_TARGET env var; network defaults to `none` (use `host` for a local target, `bridge` for external). |

## Stateful runtime / binary instrumentation

| Tool | Purpose |
| --- | --- |
| `service_session_start` | Open a persistent TCP/TLS session (regex reads, retained transcript). |
| `service_session_read` | Read until a regex or timeout; leftover bytes stay buffered. |
| `service_session_send` | Send text/hex/base64 to a persistent session. |
| `service_session_close` | Close a session and optionally save its transcript as challenge evidence. |
| `service_session_list` | List live persistent sessions. |
| `campaign_solve` | Multi-stage service loop: prompt regex -> field regexes -> per-stage solver (JSON stdin) -> send answer -> repeat until flag. |
| `campaign_status` / `campaign_stop` | Poll or stop a running campaign; persisted campaigns/stages are included. Accepts a campaign id alone (challenge resolved automatically) and can stop a campaign persisted by an earlier process. |
| `list_campaign_stages` | List per-stage prompts, parsed fields, answers, durations, and errors. Accepts `challenge_id` or `campaign_id`. |
| `local_oracle` | Run a local binary with stdin/env/args; `hook=["memcmp"]` captures compared buffers. |
| `hook_libc` | Generate and compile an LD_PRELOAD hook for memcmp/strcmp/strncmp/strcpy/strncpy/strcasecmp. |
| `debug_trace` | Scripted gdb breakpoints/commands with PIE-base resolution and captured output. |
| `decompile_headless` | Ghidra headless decompilation (rizin/objdump fallback); no GUI. |
| `vm_triage` | Locate indirect-jump dispatchers and bytecode-like blobs; returns an emulator skeleton. |
| `arx_invert` | Invert a decoded ARX/VM instruction trace from a target state and verify forward. |
| `sandbox_session_start` | Start a persistent warm Docker sandbox. |
| `sandbox_session_exec` | Exec a command in the persistent sandbox. |
| `sandbox_session_put` / `sandbox_session_get` | Copy files in/out of the sandbox. |
| `sandbox_session_stop` / `sandbox_session_list` | Stop/list persistent sandboxes. |

## Playbook memory / RAG

| Tool | Purpose |
| --- | --- |
| `index_knowledge` | Index `knowledge/playbooks/**/*.json` and `knowledge/writeups/**/*.md`. |
| `ingest_playbook` | Store/index a playbook from JSON data or a file path. |
| `ingest_writeup` | Chunk and index a Markdown write-up. Dedupes by canonical URL and content hash against the write-up registry; `url` overrides front matter; `category="auto"` classifies from the body. Returns `status` (`ingested`/`updated`/`duplicate_url`/`duplicate_hash`). |
| `ingest_writeup_batch` | Batch/folder companion with the same registry dedupe and auto-category support; reports `ingested`, `skipped`, `duplicates`, and a tracked `job_id`. |
| `lookup_writeup` | Check the registry by URL, content text, or title before ingesting. |
| `writeup_registry_stats` | Registry counts: entries, distinct hashes, URLs, chunks, duplicate sources, categories, latest update. |
| `rebuild_writeup_registry` | Backfill the registry from existing write-up documents (re-reads source front matter when available). Idempotent. |
| `prune_writeup_duplicates` | Dry run by default: reports duplicate-content registry groups and matched documents. `dry_run=false, confirm=true` removes duplicate documents/FTS rows, keeps the canonical source, and marks rows with `duplicate_of`. |
| `validate_playbook` | Validate categories, phases, provenance, placeholders, flags, and credentials. |
| `ingest_github_repository` | Import Markdown, notebooks, PDF, and HTML from a checkout, tree URL, or shallow-clone; optional release assets; checkpointed and deduplicated. |
| `ingest_github_account` | Discover and ingest an account's likely CTF/write-up repositories with the same checkpointed pipeline. |
| `ingest_pdf` | Import one local/public PDF, preserving title, pages, code blocks, links, and page references. |
| `ingest_html` | Import one local/public HTML write-up with boilerplate removal and code/link extraction. |
| `ingest_document` | Auto-detect and import one PDF, HTML, Markdown, or notebook file/URL. |
| `ingest_local_folder` | Batch ingest supported documents in a local folder with a checkpoint. |
| `add_ingestion_source` | Register a repository, account, URL, file, or folder in the persistent source registry. |
| `list_ingestion_sources` | List configured sources and their last sync state. |
| `remove_ingestion_source` | Remove a source while retaining imported knowledge. |
| `sync_ingestion_sources` | Incrementally sync configured sources with a concurrency lock and report. |
| `github_ingestion_status` | Summarize reports, checkpoints, tracked files, formats, static checks, sources, and errors. |
| `get_ingestion_status` | General ingestion status including PDF/HTML/Markdown format counts, write-up registry stats, and active/recent jobs. |
| `list_ingest_jobs` | List ingestion jobs with owner (`user@host:pid/thread`), progress counters, and active/stale state. |
| `get_ingest_job` | Show one job by id (defaults to newest) with live progress and parameters. |
| `reprocess_source` | Force a configured source to re-extract even when its content hash is unchanged. |
| `learn_from_solve` | Turn a platform-verified solve into flag-free, partially verified technique playbooks. |
| `sandbox_validate_playbook` | Opt-in runtime smoke test of one snippet in networkless Docker. |
| `list_playbooks` | List stored playbooks and their success/failure counts. |
| `search_playbooks` | Search playbooks and write-up sections; optional `multi_query=true` for weighted-RRF expansion, per-result `match_explanation`, and metadata `filters` (technique, difficulty, architecture, protections, required_tools, source_type, verified, validation_status, tags). |
| `search_knowledge` | Unified playbook/write-up search plus knowledge-base statistics; supports metadata `filters`. |
| `retrieve_playbooks` | Return full playbooks for a challenge description; optional multi-query expansion and metadata `filters`. |
| `record_attempt_feedback` | Record challenge-level technique success/failure, duration, tools, evidence, and verified-flag marker. |
| `technique_feedback_stats` | Aggregate attempt feedback by technique and category. |
| `get_related_techniques` | Read incoming/outgoing technique relationships. |
| `suggest_related_techniques` | Suggest (without persisting) related techniques by concept overlap. |
| `link_technique_relation` | Persist a related/prerequisite/follow_up/alternative relation. |
| `rebuild_technique_relations` | Rebuild automatic related links; requires `confirm=true`. |
| `knowledge_quality_report` | Report validation mix, stale records, duplicate groups, relations, attempts, and per-source yield. |
| `list_knowledge` | List documents and counts by kind, category, and verification status. |
| `get_playbook` | Load one playbook, its steps, and recent outcomes. |
| `run_playbook_step` | Dry-run or execute one rendered step (`confirm=true`); network defaults to `none`. |
| `record_playbook_outcome` | Record success/failure so retrieval ranking improves. |
| `record_execution` | Deprecated alias for `record_playbook_outcome` (marked in catalog; hidable with `CTF_HUNTER_HIDE_DEPRECATED_TOOLS=1`). |
| `update_verification_status` | Set imported/tested/verified status; `verified` requires independent evidence. |
| `list_pending_reviews` | List merge conflicts queued against validated playbooks. |
| `resolve_pending_review` | Acknowledge, dismiss, or apply a queued merge. |
| `list_playbook_versions` | List retained JSON revisions for a playbook. |
| `restore_playbook_version` | Restore a revision; requires `confirm=true`. |

## Flags and evidence

| Tool | Purpose |
| --- | --- |
| `extract_flags` | Scan text/attachment with custom/extra regexes, recursive decoders, obfuscation normalization, and transform-history provenance. |
| `analyze_tool_results` | Ingest external MCP output: flags, encoded tokens, clues, next actions, and related RAG material. |
| `record_finding` | Persist any finding; flag-like kinds also create a candidate. Returns `related_knowledge` from playbooks/write-ups. |
| `list_findings` | Findings + ranked candidates. |
| `verify_flag` | Format + artifact evidence scoring; optional confirmed CTFd submit. Placeholder/local verification challenges are refused. |
| `submit_flag_ctfd` | Submit using the challenge's `platform_id`; official response only; placeholder guard. |
| `check_flag_platform` | Probe the configured CTFd and report placeholder challenges, real challenge count, and whether submission is safe. |
| `forge_key_candidates` | Build identity+UTC-event-time key material with exhaustive separators/hashes/encodings and test XOR/RC4/AES/ChaCha against a sealed blob. |
| `key_search_ledger` | Show tested separators/hash modes/ciphers and the remaining key-search gaps. |
| `list_flag_candidates` | Ranked deduplicated candidates and verified flag. |
| `flag_provenance` | Xref/reachability check for a binary flag; flags env/debug/startup decoys. |
| `verify_service_flag` | Mark verified when a captured service transcript contains the candidate (confirm=true). |

## Knowledge and reports

| Tool | Purpose |
| --- | --- |
| `search_ctf_knowledge` | Local technique stats + Neo4j graph search. |
| `get_challenge_history` | Every run, step, finding, candidate, verification. |
| `sync_challenge_to_neo4j` | Upsert challenge graph; candidates hashed. |
| `generate_writeup` | Complete Markdown report with honest banner. |
| `search_github_resources` | Read-only repo search (token optional); leads only. |
| `decode_blob` | Recursive decoding helper with flag extraction. |
| `pwn_cyclic` | De Bruijn pattern + offset lookup. |

## Metered network oracles and the skill corpus

| Tool | Purpose |
| --- | --- |
| `probe_target` | Read a TCP/TLS opening line + free `help`/`status`, return a cost model (budget unit, max note, burst, refill, charge unit); `send_first=true` supports request-driven protocols; never spends the note quota. |
| `service_classify` | Send `help` first, then classify ECDH confirmation desk / AES-ECB oracle / generic JSON / HTTP proxy fallback and store the evidence. |
| `target_health` | Detect an expired/banned instance behind an HTTP 400/404 fallback; return latency, classification, and exponential backoff. |
| `record_service_acceptance` | Mark a flag verified when the challenge service itself returns `settled/accepted/verified=true` (or a matching `flag` field). Stores the raw response hash. |
| `verify_service_flag` | Verify a raw service transcript; auto-extracts a settled/accepted flag when `candidate` is omitted. |
| `list_skills` | Browse auto+trusted skills by category/query without loading full bodies. |
| `get_skill` | Return one skill's metadata, body, and extracted executable steps. |
| `run_skill` | Execute one skill by id against a challenge; network skills require `allow_network=true`. |
| `pwn_open` / `pwn_send` / `pwn_recv_until` / `pwn_recv_exact` / `pwn_py` / `pwn_close` | Persistent TCP/TLS session with transcript evidence; `pwn_py` runs trusted Python against the live socket. |
| `pwn_sessions` / `pwn_transcript` / `pwn_evidence` | List live sessions, inspect the transcript, or write it into the challenge evidence folder. |
| `pwn_libc_resolve` | Given a leak and a `read(addr,n)` snippet over the live session, find the libc base by mapped-page binary search and resolve symbols from the in-memory ELF dynsym. |
| `pwn_libc_info` | Parse a local libc/ELF: symbols, build id, version string, segments, and struct offsets. |
| `pwn_struct_offsets` | glibc x86-64 offsets for `_IO_FILE`, `_IO_wide_data`, `_IO_jump_t`, tcache, and malloc chunks. |
| `pwn_fsop_payload` | Build a version-safe house-of-apple-2 FILE/wide_data/jump-table blob with `__doallocate=system` and a write plan. |
| `pwn_triage` | Protections, menu strings, free/malloc contexts, jump tables, and free-without-null/UAF hints; saves `triage.json`. |
| `pwn_decompile` | Ghidra headless decompilation with rizin/objdump fallback. |
| `pwn_libc_matrix_status` / `pwn_libc_matrix` / `pwn_libc_fetch` | List, run against, or fetch the multi-libc matrix (Debian 12 and Ubuntu 24.04–26.04 by default). |
| `pwn_toolchain_status` | Report ncat/socat/pwntools/rizin/gdb/checksec/patchelf/Ghidra availability. |
| `crypto.ecb_oracle` (technique) | AES-ECB(note \|\| secret) oracle: nonce/key check, block+secret length, packed candidate blocks, parallel per-session buckets. |
| `ecb-byte-at-a-time` (skill) | Standalone version of the same attack for `run_skill`. |
| `crypto.ecdh_oracle` (technique) | Live ECDH confirmation desk: parse curve, tag search, invalid-curve small-order points, `d mod r`, CRT, `settle`; null-divisibility fallback. |
| `ecdh_oracle_attack` | MCP wrapper for the ECDH technique; records the settle acceptance automatically. |
| `tag_search` | Recover a fixed keyed-hash confirmation tag with order-2 known plaintext, a wordlist, or hashcat-style masks (`?l?d`). |
| `crypto-ecdh-confirmation-oracle` (skill) | Live-target skill for the same attack; `requires: [target]`, `network: true`. |
| `challenge_lead_search` | Build queries from a network-only challenge name/description and search GitHub + Sourcegraph; untrusted leads only. |

`search_playbooks` and `ingest_playbook` default to `compact=true` (ranked
summaries / acknowledgement). Set `compact=false` only when the full record is
needed. Playbook quality flags `missing_required_evidence` and
`missing_estimated_time` are cleared by filling `required_evidence` and
`estimated_time`; the template includes both.

## MCP disconnected after an AGENTS/config update

OpenCode can keep a stale stdio session after `AGENTS.md` or
`opencode.json` changes, producing:

```text
✗ ctf-hunter  failed: Connection closed: MCP server process exited ...
```

The server itself is usually fine. Force a fresh process and wait for the
handshake:

```bash
bash scripts/restart_ctf_hunter_mcp.sh
```

It bumps `CTF_HUNTER_MCP_REV` in the ctf-hunter environment (the config
watcher respawns the server) and exits successfully only after
`opencode mcp list` shows `✓ ctf-hunter connected`.

## Typical error codes

| Code | Meaning |
| --- | --- |
| `challenge_not_found` / `not_found` | Bad local ID. |
| `solve_in_progress` | Existing active run. |
| `confirmation_required` | CTFd submission needs `confirm=true`. |
| `missing_platform_id` | Challenge has no numeric CTFd ID. |
| `out_of_scope` | Web request left the submitted target netloc. |
| `neo4j_not_configured` | URI/password missing. |
| `docker` / `sandbox_unavailable` | Execution prerequisites absent. |

## MCP-only usage example

```text
submit_challenge(
  name="web1",
  description="Find the flag. Login page at the target.",
  target="http://10.10.10.50:8080",
  flag_regex=r"flag\{[^}]+\}",
  files=["/root/Downloads/source.zip"]
)
-> ch_...

analyze_challenge(challenge_id="ch_...")
start_autonomous_solve(challenge_id="ch_...", allow_network=true)
get_solving_status(challenge_id="ch_...")
verify_flag(challenge_id="ch_...", candidate="flag{...}")
generate_writeup(challenge_id="ch_...")
```
