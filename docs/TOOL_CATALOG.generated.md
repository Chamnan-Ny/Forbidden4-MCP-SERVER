# Generated tool catalog

Generated from the live MCP registration (319 tools).
Do not edit by hand; run `python scripts/generate_tool_catalog.py`.

| Tool | Status | Summary |
|---|---|---|
| `adaptive_budget` | active | Recommend resource-aware solve budgets from challenge complexity and current resources. |
| `adcs_auth` | active | Authenticate with an ADCS PFX via PKINIT and return the account NT hash. |
| `adcs_find` | active | Enumerate ADCS with Certipy find and surface ESC misconfigurations. |
| `adcs_request` | active | Request an ADCS certificate with Certipy using a Kerberos ccache (no password). |
| `add_hypothesis` | active | Add a new investigation hypothesis (deduplicated by title). |
| `add_ingestion_source` | active | Register a repository, account, URL, file, or folder for repeatable syncs. |
| `aes_crypt` | active | Encrypt/decrypt AES (ECB/CBC/CTR/CFB/OFB) or analyse block structure. |
| `analyze_challenge` | active | Inventory files, classify, scan local leads/decoys, and build a timeline. |
| `analyze_tool_results` | active | Analyze an external MCP/tool output for flags, clues, and next actions. |
| `arx_invert` | active | Invert a decoded ARX/VM instruction trace from a target state. |
| `attach_evidence` | active | Attach an artifact/row/offset to a flag candidate. |
| `attack_tree_plan` | active | Return the ranked attack-tree frontier (parent/child hypotheses, proof gates, next branch). |
| `attribute_identity` | active | Look up linked handles, CDN UIDs, IPs, user agents, files, and events. |
| `audio_spectrogram` | active | Render an audio file as a spectrogram image. |
| `barcode_decode` | active | Decode QR codes and barcodes with zbarimg. |
| `benchmark_model_profiles` | active | Benchmark configured model endpoints on local deterministic CTF tasks. |
| `binary_buildinfo` | active | Identify compiler, Go module metadata, build ID, and packer markers. |
| `browser_automation` | active | Run a Playwright browser script for an authorized web challenge. |
| `browser_triage` | active | Parse a Chromium/Firefox browser database (History, places.sqlite). |
| `call_deferred_tool` | active | Invoke a tool that was deferred by ``CTF_HUNTER_TOOL_PROFILE=deferred``. |
| `call_specialist_tool` | active | Invoke a specialist tool through the central MCP connection. |
| `campaign_solve` | active | Solve a live multi-stage service in one loop. |
| `campaign_status` | active | Return live campaign progress plus persisted stage/campaign rows. |
| `campaign_stop` | active | Request a running campaign to stop. |
| `challenge_fingerprint` | active | Build a feature query from the challenge artifacts and retrieve techniques. |
| `challenge_lead_search` | active | Search public code/repositories for a network-only challenge. |
| `check_dead_ends` | active | Check whether an approach already failed on this challenge. |
| `check_flag_platform` | active | Probe the configured CTFd and detect placeholder/local verification challenges. |
| `classical_crack` | active | Solve Caesar, affine, Vigenere, rail fence, Atbash, and ROT47. |
| `classify_challenge` | active | Classify a challenge into primary/secondary categories with evidence signals. |
| `clear_specialist_cache` | active | Clear cached specialist tool results. |
| `crack_file` | active | Extract and crack a password-protected zip/rar/7z/pdf/office/KeePass file. |
| `debug_trace` | active | Run a scripted gdb trace and return the captured log. |
| `decode_blob` | active | Recursively decode base64/hex/base32/URL/ROT13/binary content and find flags. |
| `decode_dns_exfil` | active | Reassemble DNS-label exfiltration into bytes. |
| `decompile_headless` | active | Decompile a binary without a GUI. |
| `decompile_managed` | active | Decompile Android/Java, .NET, Python bytecode, or WebAssembly. |
| `delete_challenge` | active | Delete a challenge, its records, and its workspace. |
| `discover_challenge_leads` | active | Scan the workspace and extra folders for write-ups, READMEs, and manifests. |
| `disk_extract` | active | Extract one inode from a disk image with ``icat``. |
| `disk_triage` | active | Parse a disk image with SleuthKit and extract interesting text files. |
| `dns_events` | active | Return captured DNS queries (potential exfil data). |
| `dns_start` | active | Start a UDP DNS query logger for out-of-band exfiltration. |
| `dns_stop` | active | Stop a DNS listener. |
| `document_triage` | active | Triage a PDF or Office/ODF document. |
| `dtmf_decode` | active | Decode DTMF tones from an audio file into the dialed key sequence. |
| `ecdh_oracle_attack` | active | Run the invalid-curve ECDH confirmation-oracle attack end to end. |
| `ecdsa_nonce_reuse` | active | Recover an ECDSA/DSA private key from a reused or known nonce. |
| `email_triage` | active | Parse an .eml message: headers, body, URLs, attachments, and flags. |
| `evaluation_cases` | active | List the authorized local evaluation dataset cases and metrics definition. |
| `evaluation_report` | active | Read a persisted evaluation report (latest under reports/ when path is omitted). |
| `evidence_log` | active | Persist a shell command and its output as challenge evidence. |
| `evtx_triage` | active | Parse a Windows .evtx log with python-evtx. |
| `execute_ctf_workflow` | active | Run a bounded solve synchronously and return the result. |
| `extract_flags` | active | Extract flags from text, a tool output, or an attachment. |
| `flag_provenance` | active | Check whether a flag is reachable from the normal success path or is a decoy. |
| `forensics_autotriage` | active | Run the default network-forensics chain and return next actions. |
| `forensics_help` | active | Return the new artifact-first forensic tools and the recommended order. |
| `forge_key_candidates` | active | Forge identity+event-time keys and test XOR/RC4/AES/ChaCha layouts. |
| `generate_solving_strategy` | active | Generate ranked hypotheses, local techniques, and specialist-MCP routes. |
| `generate_writeup` | active | Generate a complete Markdown write-up from persisted evidence. |
| `geo_browser_pivot` | active | Browser fallback for Google Lens/Yandex upload or Street View screenshots. |
| `geo_corridor_scan` | active | Find transmission towers on a road corridor next to a waterway. |
| `geo_exif` | active | Read EXIF/Geotag data and compute the capture-time sun/shadow heading. |
| `geo_format_flag` | active | Format a coordinate in the challenge flag shape, rounded as requested. |
| `geo_geocode` | active | Forward-geocode a place name or address with Nominatim. |
| `geo_mapillary` | active | Find nearby Mapillary street-level images. |
| `geo_ocr` | active | OCR an image with Tesseract, including Khmer language-pack bootstrap. |
| `geo_osm_features` | active | Fetch nearby OpenStreetMap features (POIs, roads, waterways, shops). |
| `geo_parse_flag` | active | Parse and range-check a coordinate flag such as ``AICA{11.5000,104.8000}``. |
| `geo_pluscode` | active | Encode a coordinate as an Open Location Code, or decode a plus code. |
| `geo_reverse_geocode` | active | Reverse-geocode a coordinate with Nominatim (address, road, district). |
| `geo_reverse_image` | active | Reverse image search with configured Google Vision / Bing keys. |
| `geo_scene_report` | active | Run the full photo-geolocation triage: EXIF, OCR, VLM, reverse search. |
| `geo_streetview` | active | Check Google Street View coverage and download the panorama image. |
| `geo_tile_mosaic` | active | Download and stitch a satellite/topographic mosaic with optional markers. |
| `geo_vlm` | active | Describe a geolocation photo with a configured VLM (OpenAI-compatible or Ollama). |
| `get_challenge` | active | Show one challenge with attachments, classification, and latest run. |
| `get_challenge_history` | active | Show the complete investigation history for a challenge. |
| `get_ingest_job` | active | Show one ingestion job (default: the newest job) with live progress. |
| `get_ingestion_status` | active | Show document/repository checkpoints, formats, sources, and errors. |
| `get_playbook` | active | Load one playbook with all steps and recent outcomes. |
| `get_related_techniques` | active | Return explicit/automatic technique relationships for a playbook. |
| `get_server_status` | active | Return server health, database location, and active autonomous runs. |
| `get_skill` | active | Return one skill's metadata, full body, and executable steps. |
| `get_solving_status` | active | Read persisted progress, technique steps, candidates, handoffs, and results. |
| `github_ingestion_status` | active | Summarize ingestion reports, checkpoints, formats, and recent errors. |
| `gopher_url` | active | Build a gopher:// URL for SSRF pivots (Redis, FastCGI, MySQL, HTTP). |
| `hash_crack` | active | Crack password hashes with John the Ripper. |
| `hash_extend` | active | Forge a length-extended hash for MD5, SHA-1, or SHA-256. |
| `hook_libc` | active | Generate and compile an LD_PRELOAD hook for memcmp/strcmp/strncmp/strcpy. |
| `http_parallel` | active | Send independent HTTP requests concurrently, one cookie jar per request. |
| `http_request` | active | Send one HTTP request through a stateful session. |
| `http_session_close` | active | Close a stateful HTTP session and drop its cookies. |
| `http_session_list` | active | List live HTTP sessions with their base URL, cookies, and headers. |
| `http_session_start` | active | Open a stateful HTTP session that keeps cookies and headers between calls. |
| `image_layers` | active | Split an image into RGB bit planes and channels; optionally XOR two images. |
| `index_knowledge` | active | Index knowledge/playbooks/*.json and knowledge/writeups/*.md for RAG. |
| `ingest_document` | active | Auto-detect and ingest one PDF, HTML, Markdown, or notebook document. |
| `ingest_github_account` | active | Discover and ingest likely CTF write-up repositories for a GitHub account. |
| `ingest_github_repository` | active | Extract playbooks from a local checkout or shallow-clone a GitHub repo. |
| `ingest_html` | active | Ingest a local or public HTML write-up with boilerplate removal. |
| `ingest_local_folder` | active | Ingest every supported write-up in a local folder using its checkpoint. |
| `ingest_pdf` | active | Ingest a local or public PDF write-up, preserving page references. |
| `ingest_playbook` | active | Store and index a structured playbook from JSON data or a file path. |
| `ingest_writeup` | active | Chunk and index a Markdown write-up for retrieval. |
| `ingest_writeup_batch` | active | Index one or more Markdown write-ups, or a folder, for retrieval. |
| `inspect_challenge_file` | active | Inspect one attachment path inside the challenge workspace. |
| `inspect_challenge_files` | active | Inspect attachments without executing them and record flag candidates. |
| `install_tool` | active | Plan or execute an allow-listed package install for a missing tool. |
| `integrations_status` | active | Report which external MCPs, local binaries, and services are really available. |
| `investigation_artifact_graph` | active | Return the artifact relationship graph (nodes, edges, roots, children, stats). |
| `investigation_bootstrap` | active | Register artifacts, discover/extract nested files, scan, and seed hypotheses. |
| `investigation_correlate` | active | Find clues (URLs, domains, emails, hashes, usernames, IPs) shared across artifacts. |
| `investigation_export` | active | Export a reproducible JSON + Markdown investigation report (graph, hypotheses, steps). |
| `investigation_failure_analysis` | active | Classify failed steps and propose alternative techniques. |
| `investigation_next_actions` | active | Return prioritized evidence-supported next actions for this challenge. |
| `investigation_overlooked_evidence` | active | List unscanned artifacts, unextracted archives, untested hypotheses, and weak candidates. |
| `investigation_reconstruct_fragments` | active | Reassemble flags split across multiple artifacts/fragments. |
| `investigation_resume_state` | active | Return persisted checkpoint state and how to resume an interrupted investigation. |
| `investigation_scan_artifacts` | active | Scan unscanned (or errored) artifacts for flags and reconstruct fragments. |
| `investigation_status` | active | Show artifact coverage, ranked hypotheses, recent events, and next actions. |
| `js_analyze` | active | Extract endpoints, secrets, JWTs, source maps, and flags from JavaScript. |
| `jwt_crack` | active | Try to recover an HMAC JWT secret from a wordlist. |
| `jwt_forge` | active | Forge JWT variants from an existing token. |
| `jwt_inspect` | active | Decode a JWT header and payload, check expiry, and flag weak settings. |
| `kdf_search` | active | Compose candidate keys from named inputs and test a verifier. |
| `kerberos_to_ccache` | active | Convert a base64/kirbi Kerberos ticket to MIT ccache with impacket. |
| `key_search_ledger` | active | Show tested separators/hashes/ciphers and the remaining search gaps. |
| `khmer_decode` | active | Decode Khmer text from an image or string, with transliteration and slang. |
| `khmer_lexicon` | active | Browse the built-in Khmer CTF/slang lexicon. |
| `khmer_status` | active | Preflight check for Khmer OCR, transliteration, and the slang lexicon. |
| `khmer_transliterate` | active | Transliterate Khmer text and return uppercase no-space flag candidates. |
| `knowledge_quality_report` | active | Summarize validation, disputes, duplicates, relations, and source quality. |
| `lcg_recover` | active | Recover LCG parameters from consecutive outputs and predict the next values. |
| `learn_from_solve` | active | Capture a solved challenge as reusable, flag-free knowledge. |
| `link_technique_relation` | active | Persist a directed related/prerequisite/follow_up/alternative relation. |
| `list_campaign_stages` | active | List persisted stages for a multi-stage challenge. |
| `list_challenges` | active | List recent challenge sessions. |
| `list_failures` | active | List challenge-scoped failed approaches, newest first. |
| `list_findings` | active | List persisted findings and flag candidates for a challenge. |
| `list_flag_candidates` | active | List ranked, deduplicated flag candidates and their verification status. |
| `list_hypotheses` | active | List investigation hypotheses (optionally filtered by status). |
| `list_ingest_jobs` | active | List ingestion jobs with owner, progress, and active/stale state. |
| `list_ingestion_sources` | active | List persistent ingestion sources and their last sync state. |
| `list_intermediate_secrets` | active | List recorded intermediate secrets for a challenge, optionally by kind. |
| `list_knowledge` | active | List indexed documents and show knowledge-base counts by category. |
| `list_pending_reviews` | active | List validated-record merge conflicts awaiting human review. |
| `list_playbook_versions` | active | List retained JSON revisions for a playbook. |
| `list_playbooks` | active | List stored playbooks and their success/failure counts. |
| `list_skills` | active | Browse the executable skill corpus (compact metadata, no full bodies). |
| `list_specialists` | active | List connected/available specialist MCP servers and their tool counts. |
| `list_stage_state` | active | List typed cross-stage state for a challenge and return its summary. |
| `listener_events` | active | Return captured callback events, artifacts and extracted flag candidates. |
| `listener_start` | active | Start (or reuse) a managed HTTP/HTTPS callback listener. |
| `listener_status` | active | Show status for one callback listener or all active listeners. |
| `listener_stop` | active | Stop a managed HTTP/HTTPS callback listener. |
| `lnk_triage` | active | Parse Windows .lnk shortcut files (single file or directory tree). |
| `local_oracle` | active | Run a local binary with controlled input/env and capture its output. |
| `lookup_writeup` | active | Check the write-up registry by URL, content text, or title. |
| `map_playbook_tools` | active | Map an existing playbook's ordered steps to specialist MCP tools. |
| `memory_triage` | active | Run Volatility 3 plugins against a memory image. |
| `model_router_status` | active | Show configured model profiles, capabilities, context windows, costs, and outcomes. |
| `mt19937_clone` | active | Clone Python's MT19937 state from 624 consecutive 32-bit outputs. |
| `one_gadget` | active | Find one-gadget execve("/bin/sh") offsets in a libc. |
| `orchestrate_specialists` | active | Discover, select, and optionally invoke relevant specialist tools. |
| `payload_library` | active | Look up curated payloads for SQLi, SSTI, LFI, SSRF, XXE, cmdi, upload, |
| `pcap_tls_decrypt` | active | Decrypt TLS traffic in a pcap with an SSLKEYLOGFILE. |
| `pcap_triage` | active | Inventory a pcap: HTTP objects, DNS label clusters, hostnames, timeline. |
| `php_filter_chain` | active | Generate a PHP filter chain that synthesizes ``code`` when included. |
| `prefetch_triage` | active | Parse Windows Prefetch (.pf) files with libscca. |
| `probe_target` | active | Read a TCP/TLS service opening line and its free commands, with a cost model. |
| `prune_missing` | active | Report or delete indexed documents whose source file is gone. |
| `prune_writeup_duplicates` | active | Prune documents belonging to duplicate-content write-up sources. |
| `pwn_close` | active | Close a pwn session, optionally saving its transcript as evidence. |
| `pwn_crash_triage` | active | Run an exploit locally with a SIGSEGV/SIGSYS handler and parse the crash. |
| `pwn_cyclic` | active | Generate a de Bruijn cyclic pattern and optionally find a subpattern offset. |
| `pwn_decompile` | active | Decompile a challenge binary with Ghidra headless, rizin, or objdump. |
| `pwn_evidence` | active | Write a session transcript into the challenge evidence folder and index it. |
| `pwn_fsop_payload` | active | Build a version-safe house-of-apple-2 FILE/wide_data/jump-table blob. |
| `pwn_gadgets` | active | Scan a libc file/memory image or a cached profile for ROP gadgets. |
| `pwn_heap_replay` | active | Run a local challenge and log every malloc/free/calloc/realloc. |
| `pwn_heap_sim` | active | Simulate malloc/free order and return the resulting glibc heap layout. |
| `pwn_libc_cache` | active | List cached libc profiles, or guess a profile from a leaked pointer. |
| `pwn_libc_fetch` | active | Download common Ubuntu libc builds into the matrix directory. |
| `pwn_libc_info` | active | Parse a local libc/ELF file and return symbols, build id, version, offsets. |
| `pwn_libc_matrix` | active | Run an exploit script against each libc build in the matrix. |
| `pwn_libc_matrix_status` | active | List libc builds available for cross-version exploit testing. |
| `pwn_libc_profile` | active | Resolve the exact remote libc, dump its image, and build a gadget profile. |
| `pwn_libc_resolve` | active | Resolve the exact remote libc from an arbitrary-read primitive. |
| `pwn_open` | active | Open a persistent TCP/TLS pwn session that survives across tool calls. |
| `pwn_orw_chain` | active | Build a seccomp-safe open/read/write ROP chain from a libc profile. |
| `pwn_plan` | active | Fingerprint a pwn challenge and retrieve the most relevant techniques. |
| `pwn_py` | active | Execute trusted Python against a live pwn session. |
| `pwn_recv` | active | Receive up to n bytes; returns text and hex. Does not block past timeout. |
| `pwn_recv_all` | active | Drain everything currently buffered on the socket. |
| `pwn_recv_exact` | active | Receive exactly n bytes or fail after timeout. |
| `pwn_recv_until` | active | Receive through a marker (inclusive). Marker can be utf-8 or hex. |
| `pwn_seccomp` | active | Decode a seccomp-BPF allow-list and recommend an exploitation strategy. |
| `pwn_send` | active | Send text, hex, or base64 bytes to a persistent pwn session. |
| `pwn_sessions` | active | List live pwn sessions with byte counts and unread buffer sizes. |
| `pwn_struct_offsets` | active | Return glibc x86-64 struct offsets for _IO_FILE/_IO_wide_data/_IO_jump_t. |
| `pwn_toolchain_status` | active | Report pwn tooling (ncat, pwntools, rizin, gdb, checksec, patchelf, Ghidra). |
| `pwn_transcript` | active | Return the latest transcript bytes for a session (text and hex tail). |
| `pwn_triage` | active | Run pwn-focused static triage: protections, menu strings, free sites, UAF hints. |
| `pyinstaller_extract` | active | Extract a PyInstaller one-file executable's CArchive and decompile scripts. |
| `rank_hypotheses` | active | Rank hypotheses by evidence support, status, and un-attempted linked techniques. |
| `readiness_report` | active | Check external binaries, Python modules, wordlists, Khmer OCR, and the solver image. |
| `rebuild_technique_relations` | active | Rebuild automatic related-technique links from concept signatures. |
| `rebuild_writeup_registry` | active | Backfill the write-up registry from documents already in the database. |
| `recommend_specialists` | active | Recommend specialist servers/tools from category and playbook signals. |
| `reconstruct_flag_fragments` | active | Reassemble a flag from arbitrary text fragments (ordered/permuted part files). |
| `reconstruct_timeline` | active | Normalize mixed-offset timestamps and attribute identities across sources. |
| `record_artifact_recovery` | active | Record a flag read from the target artifact as strong evidence. |
| `record_attempt_feedback` | active | Record challenge-specific technique feedback for future ranking. |
| `record_execution` | deprecated -> `record_playbook_outcome` | [DEPRECATED: use record_playbook_outcome] Record a playbook execution result (alias for record_playbook_outcome). |
| `record_failure` | active | Record a challenge-scoped failed approach (a dead end). |
| `record_finding` | active | Persist a finding from any source (decompiler function, memory offset, HTTP response). |
| `record_intermediate_secret` | active | Record an intermediate secret (password/key/token/url/path/username/partial_flag/artifact/other). |
| `record_model_outcome` | active | Record a model/profile solve outcome for routing statistics and benchmarking. |
| `record_playbook_outcome` | active | Record whether a playbook step worked so its score improves over time. |
| `record_service_acceptance` | active | Mark a flag verified when the challenge service itself settled it. |
| `record_stage_state` | active | Record or update a typed cross-stage state item (credential/key/token/artifact/session/capability/proof/etc). |
| `record_step` | active | Record a manual analysis step for the timeline and write-up. |
| `recover_prng_seed` | active | Brute-force ``random.seed(int)`` from an observed encoded value. |
| `refresh_specialist_registry` | active | Initialize/reinitialize specialist servers and refresh the tool registry. |
| `registry_triage` | active | Run RegRipper on a Windows registry hive and highlight useful lines. |
| `remove_ingestion_source` | active | Remove a persistent ingestion source. Existing playbooks are retained. |
| `reprocess_source` | active | Force a configured source to re-extract and re-enter the review pipeline. |
| `resolve_pending_review` | active | Acknowledge, dismiss, or apply one queued merge conflict. |
| `resource_status` | active | Show CPU, load, memory, disk, active runs, and sandbox availability. |
| `restore_playbook_version` | active | Restore a retained playbook revision. Requires confirm=true. |
| `retrieve_playbooks` | active | Return full playbooks, including phases, for a challenge description. |
| `route_external_mcp` | active | Return the recommended specialist MCPs and exact next actions for a category. |
| `route_model` | active | Recommend a primary model profile and fallback chain for a task complexity/category. |
| `rsa_attack` | active | Run the standard RSA attacks and decrypt when a factor is recovered. |
| `rsa_batch_gcd` | active | Factor RSA moduli that share a prime (batch GCD). |
| `run_evaluation_suite` | active | Run the isolated evaluation suite in a subprocess and return aggregate metrics. |
| `run_playbook_step` | active | Render and optionally execute one playbook step. |
| `run_skill` | active | Execute one skill against a challenge and return its result. |
| `run_solver` | active | Run AI-written solver code inside an isolated Docker workspace. |
| `run_technique` | active | Run one registered local technique synchronously for hypothesis-driven investigation. |
| `sandbox_session_exec` | active | Execute a command in a persistent sandbox session. |
| `sandbox_session_get` | active | Copy a file out of a persistent sandbox session. |
| `sandbox_session_list` | active | List persistent sandbox sessions and whether their containers run. |
| `sandbox_session_put` | active | Copy a local file into a persistent sandbox session. |
| `sandbox_session_start` | active | Start a persistent warm Docker sandbox (keeps compiled tools/state). |
| `sandbox_session_stop` | active | Stop and remove a persistent sandbox session. |
| `sandbox_validate_playbook` | active | Run one playbook snippet in a networkless Docker sandbox. |
| `scan_decoys` | active | Extract embedded 'stop analyzing / the flag is X' claims and fake flags. |
| `search_ctf_knowledge` | active | Search reusable technique outcomes and optionally the Neo4j knowledge graph. |
| `search_github_resources` | active | Search public GitHub repositories for CTF write-ups, tools, or challenge names. |
| `search_knowledge` | active | Search playbooks and indexed write-up sections with flag redaction. |
| `search_playbooks` | active | Search playbooks and write-up sections by evidence or keywords. |
| `search_specialist_tools` | active | Search the central registry of specialist tools. |
| `search_tool_catalog` | active | Search the live MCP tool catalog by name or description. |
| `service_classify` | active | Classify a target protocol without assuming a banner. |
| `service_session_close` | active | Close a persistent service session and optionally save its transcript. |
| `service_session_list` | active | List live persistent service sessions. |
| `service_session_read` | active | Read from a persistent service session. |
| `service_session_send` | active | Send data to a persistent service session (text, hex, or base64). |
| `service_session_start` | active | Open a persistent TCP/TLS session and keep it alive across tool calls. |
| `set_challenge_category` | active | Correct a challenge category and invalidate the active plan by reclassifying. |
| `set_challenge_platform_id` | active | Attach or change the numeric CTFd challenge ID used for verification. |
| `skill_activate` | active | Dynamically rank and activate relevant skills (plus dependencies) for a challenge. |
| `skill_dependencies` | active | Resolve a skill's transitive dependencies with cycle/missing detection. |
| `skill_hierarchy` | active | Return the skill hierarchy grouped by category and level (category/technique/advanced). |
| `skill_manager_status` | active | Show structured skill registry overview, hierarchy counts, and validation hint. |
| `skill_validate` | active | Validate skill metadata, instructions, references, dependencies, duplicates, and tools. |
| `skill_weaknesses` | active | Identify weak/failing skills from run telemetry with improvement recommendations. |
| `smb_start` | active | Start an SMB share (impacket-smbserver) for file transfer and exfiltration. |
| `smb_status` | active | Show an SMB listener and the files received in its share. |
| `smb_stop` | active | Stop an SMB listener. |
| `specialist_cache_stats` | active | Show the in-memory specialist result cache used to avoid duplicate calls. |
| `specialist_health` | active | Check one or all specialist servers. |
| `sqlite_triage` | active | Inspect any SQLite database: tables, columns, row counts, previews, flags. |
| `sqlmap_scan` | active | Run sqlmap in batch mode against an authorized URL. |
| `ssti_probe` | active | Probe one parameter for server-side template injection. |
| `sstv_decode` | active | Decode SSTV images from a WAV/MP3 recording and OCR the frames. |
| `stager_create` | active | Create a polling command-stager session for a running listener. |
| `stager_output` | active | Return output uploaded by a stager session. |
| `stager_queue` | active | Queue a shell command for a stager session. |
| `stager_status` | active | Return queued/sent commands and recent output for a stager session. |
| `start_autonomous_solve` | active | Start the autonomous ANALYZE -> PLAN -> EXECUTE -> OBSERVE -> ADAPT loop. |
| `stego_palette_sampler` | active | Extract a bit stream from sampled pixels and a small palette. |
| `stegseek_crack` | active | Crack a steghide passphrase with stegseek and extract the payload. |
| `stop_autonomous_solve` | active | Request a cooperative stop. The engine stops before the next technique. |
| `stop_specialist` | active | Stop one live specialist process to free RAM. It restarts on demand. |
| `submit_challenge` | active | Create a challenge workspace, copy attachments, and persist metadata. |
| `submit_flag_ctfd` | active | Submit a flag to CTFd using the challenge's configured platform_id. |
| `suggest_related_techniques` | active | Suggest related techniques without persisting relationships. |
| `sync_challenge_to_neo4j` | active | Upsert the challenge, techniques, findings, and hashed candidates into Neo4j. |
| `sync_ingestion_sources` | active | Sync configured sources incrementally. |
| `sync_skills` | active | Sync skills/*.md into the knowledge DB and return active counts. |
| `tag_search` | active | Recover a fixed keyed-hash tag from a live ECDH confirmation desk. |
| `target_health` | active | Check whether an authorized target is healthy or a proxy fallback. |
| `technique_feedback_stats` | active | Aggregate challenge-specific success/failure evidence for techniques. |
| `tool_alternatives` | active | Return alternative tools for a missing/unavailable tool (or all missing tools). |
| `tool_capabilities` | active | Inventory available binaries/Python modules, versions, categories, and alternatives. |
| `toolchain_status` | active | Report availability and versions of the exploit toolchain. |
| `unpack_binary` | active | Detect and unpack UPX-packed binaries without modifying the original. |
| `unpack_python_loader` | active | Unpack a Python ``.pyc`` loader and any reachable marshalled stages. |
| `update_failure_status` | active | Mark a failure record ``dead_end``, ``superseded``, or ``reopened``. |
| `update_hypothesis` | active | Update hypothesis status (open/supported/refuted/confirmed), confidence, or evidence. |
| `update_verification_status` | active | Update provenance status; ``verified`` needs independent evidence. |
| `usb_hid_decode` | active | Decode USB HID keyboard traffic from a pcap into typed text. |
| `validate_playbook` | active | Validate a public-schema playbook without saving it. |
| `verify_flag` | active | Validate a candidate format and score it against local artifact evidence. |
| `verify_service_flag` | active | Mark a flag verified when the challenge service printed it. |
| `vm_triage` | active | Locate a custom VM's dispatch loop, handlers, and bytecode-like blobs. |
| `wasm_triage` | active | Convert a WebAssembly module to WAT and summarize imports, exports, and strings. |
| `web3_contract` | active | Inspect a contract: code, balance, optional eth_call, and storage slots. |
| `web3_decode_calldata` | active | Split calldata into a 4-byte selector and 32-byte argument words. |
| `web3_info` | active | Read chain ID, block number, client, gas price, and unlocked accounts. |
| `web3_rpc` | active | Send one Ethereum JSON-RPC request. |
| `web_fuzz` | active | Fuzz a URL path or parameter with ffuf and return status/length results. |
| `writeup_registry_stats` | active | Return write-up registry counts, URLs, hashes, and categories. |
| `ws_probe` | active | Connect to a WebSocket, send messages, and capture replies. |
| `xor_crack` | active | Break repeating-key XOR by Hamming distance and frequency scoring. |
