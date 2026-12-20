# Changelog

## Unreleased — structured skill manager, capability/resource/model layer, evaluation

### Third gap-closure pass (real-corpus solvers, web corpus, sandbox fix)

- Real-corpus automated 16-case replay improved from **7/16 (43.75%)** to
  **13/16 strong (81.25%)** and **13/16 exact (81.25%)**, classification
  **16/16 (100%)**, mean 12.71 s (13/16 strong, mean 15.21 s under
  `CTF_HUNTER_ANALYZER_SANDBOX=strict` with the compact image). New recoveries:
  - **hidden-escrow** via `forensics.ooxml_kdf_pipeline` (DKIM `bh` truncated to
    7 bytes / 14 hex chars found by prefix probing; JSON record-context
    ranking selects the settlement code over decoy auth codes).
  - **View Source** via `misc.split_flag_assembly` (HTML comment prefix +
    base64 secret suffix; hardened fragment extraction against comment/JSON
    delimiter false positives).
  - **CADT Crypto 12.txt** via upgraded `crypto.hash_lookup` (bounded
    rockyou/SHA-512 cracking plus `PREFIX{password}` template substitution) and
    exact generic placeholder detection (`CADT{password}`).
  - **Stark's Hidden Protocol** via `stego.steghide` filename/context-derived
    passphrases (with bounded stegseek fallback).
  - **Eigenstate Collapse** via `reverse.crypto_chain_oracle` and
    `multistage_crypto.py` (Fermat factorisation, Wiener, Berlekamp-Massey LFSR
    prediction, MITM subset-sum, SHA-256/AES-256-CBC inversion).
  - **Ghost Route** via `osint.artifact_clue_assembly` (archive text,
    EXIF UserComment base64 decode/GPS, calendar OCR + red-circle day
    detection, alias extraction, vendor table correlation and structured flag
    assembly).
- Added `forensics.ooxml_kdf_pipeline` (archive/OOXML/VBA/email/LNK clue
  extraction, bounded HKDF-SHA256/AES-GCM decryption with prefix-length probing,
  and JSON-record context ranking against workbook/message clues). Hidden-escrow
  is now recovered from the actual archived AEAD blob: the DKIM body hash was
  truncated to 7 bytes (14 hex chars), which the prefix sweep finds, and the
  settlement code is ranked above the two decoy auth codes because its
  entity/transaction/amount record matches the hidden worksheet. Also sorted
  technique candidate verification by confidence so a context-matched winner is
  promoted before decoys stop the solve. Synthetic + real-artifact tests added.
- Fixed analyzer-sandbox path rewriting to be single-pass (files directly under
  `/tmp` no longer become `/tmp/ctfin/0/ctfin/0/...`), added EXIF `UserComment`
  base64 decoding (`ZONE:RK7`) to `exif_report`, and hardened `flags.py`
  fragment extraction against HTML/JS comment and JSON/CSS attribute slices.
- Added 12 official-documentation web-exploitation skills (OAuth PKCE/mix-up,
  SAML XSW, CRLF response splitting, PHP filter-chain LFI, NoSQL operator
  injection, server-side prototype pollution, postMessage origin confusion,
  DNS-rebinding SSRF, cookie tossing/session fixation, multipart parser
  confusion, HTTP parameter pollution/verb tampering, SSTI fingerprinting).
- Deduplicated four generated challenge skill files (`multi-writeups` copies
  identical to `psechopath` copies) so 3,301 files map one-to-one to 3,301
  unique IDs. Live DB: **3,301 skills, 451 active, 2,826 technique / 466
  advanced / 9 category, 3,740 dependency edges, 450/451 active with two
  dependencies, 0 invalid, 0 warnings**, 77 documentation syntheses / 173
  researched skills.
- Slimmed the solver image from **10.5 GB to 3.65 GB** (`ctf-hunter-solver:latest`,
  image ID `dfe4e87edadb`) with multi-stage optional profile images instead of
  one kitchen-sink default:
  - `latest` 3.65 GB: core solver/analyzer stack (pwntools/z3/angr/sympy/fpylll,
    John, OCR, trimmed/stripped rizin 0.9.1 + radare2/r2, 7z, stegseek, zsteg,
    tshark/SleuthKit/binwalk/exiftool, Node, YARA/capa, pypykatz/dissect,
    oletools/pylnk3, pypdf/openpyxl/python-docx/pikepdf, wasmtime/wabt,
    impacket/certipy/google-auth).
  - `blockchain` 4.06 GB (web3/eth-account/py-solc-x, solc 0.4–0.8, Foundry),
    `mobile` 4.49 GB (OpenJDK/javap + jadx, .NET runtime + ILSpyCmd 9.1 via a
    builder stage that discards the SDK, Mono, Frida), `audio` 3.98 GB
    (faster-whisper + pinned av; no baked weights), `forensics` 4.05 GB
    (OpenCV/SciPy/matplotlib), `sage` 6.74 GB (SageMath + QEMU system/user).
    A `full` union target is defined for combined workloads.
  - Whisper weights moved out of the image to the host cache
    (`$CTF_HUNTER_CACHE_DIR/whisper`), mounted read-only at `/opt/whisper` by
    `run_solver` and persistent sandboxes; `fetch-whisper-models` /
    `docker/solver/fetch-whisper-models.sh` downloads them on demand.
  - Rizin trimmed from ~770 MB to the 4 common binaries (`rizin`, `rz-bin`,
    `rz-asm`, `rz-ax`), debug-stripped, with static archives/sigdb removed;
    heavy layers moved to profiles and package version churn removed from the
    base build.
  - `run_solver(profile="auto|base|blockchain|mobile|audio|forensics|sage|full")`
    auto-selects a profile from imports/commands (default `auto`, base when no
    optional toolchain signal); `sandbox_session_start(profile=...)` supports
    the same tags. Sage Python scripts route through `sage -python`.
  - Verified every built profile with command/import probes, end-to-end
    auto-profile solver runs, and a strict analyzer-sandbox 16-case corpus
    replay at 13/16 strong (`corpus-evaluation-automated-16-strict.json`).
- Reran the 33-case isolated evaluation and frontier tier against the 451-active
  skill corpus: full **33/33 recovery, 1.0 strong/category/skill/technique/
  stage/evidence, 104 executed, 0 unnecessary, mean 13.94 s**; frontier
  **18/18, 54 executed, 0 unnecessary, mean 11.67 s** (verified rate 0.0
  offline as expected). Reports refreshed at
  `benchmarks/results/evaluation-full.*` and `evaluation-frontier.*`.
- Tests: **466/466 passing** (new `tests/test_gap_closure2.py`,
  `tests/test_real_competition_flows.py` local HTTP/HTTPS crawl+redirect+header
  end-to-end solves, solver profile resolution/auto-detection/whisper-mount
  tests, env-profile discovery/reviewer fallback, analyzer `/tmp` regression,
  unique-ID assertions, new web gap IDs, and model-review provider-error
  advisory test).
- Live provider probe repeated: all eight discovered Laalaa models still return
  `HTTP 401 authentication_error: This API key has expired`; mock-tested
  transport and optional reviewer remain green. Added `--from-env` profile
  discovery (OpenAI/Anthropic/DeepSeek/Ollama/custom env variables) and made
  the optional reviewer fall back to those env profiles when no file profiles
  are configured, with mock-HTTP coverage. No live model-quality claim.

### Second gap-closure pass (real-corpus misses, profiles, benchmarks)

- Added generic `crypto.lcg_truncated` (LLL+CVP lattice recovery for
  high-bit-truncated LCG readings, SHA-256 state keystream variants, zip/tar
  parameter discovery, fpylll main-thread preload so worker threads work) and
  `reverse.stack_vm` (ELF `.rodata` stack-machine bytecode extraction + Z3
  symbolic solving), with planner signal hints and end-to-end tests. Real-corpus
  replay now recovers Depths of the Kraken and The Chronovault from artifacts.
- `verify()` detects placeholder/redacted flag-shaped samples (for example
  `HackCTF{...redacted...}`) as low-confidence candidates so decoys no longer
  trigger early strong-candidate stops. Classifier adds plural keyword matching
  (without double-counting separate forms), `pwn` filename hints, forensic
  `seized`/`laptop` terms, stronger `reverse engineering` weight, and a 0.33
  secondary-category threshold.
- Independent attack-tree frontier branches now execute concurrently inside
  adaptive waves via `parallel_branch_techniques` + bounded `max_parallel`
  workers; orchestrator records parallel-branch events/results.
- Optional model-assisted second opinion for verification
  (`verification.model_review_candidate`) using configured provider profiles and
  `call_with_fallback`; disabled by default via `CTF_HUNTER_MODEL_REVIEW_ENABLED`
  and advisory only (disagreement extends experiments, never auto-accepts).
  Mock-provider tests included.
- New `lite` (`minimal`) MCP tool profile: 45 workflow essentials plus
  `call_deferred_tool` (46 visible); `deferred` remains 102 core + gateway
  (103 visible), with long-tail tools searchable/deferred. `.env.example`,
  README, AGENTS, architecture/tools docs updated; stdio tests cover both.
- Fixed `SkillStore.sync()` fingerprint to hash every skill file's
  path/size/mtime, so editing an older file reindexes even when another file has
  a newer/future mtime; added regression test.
- Enriched 277 legacy active skills with a second keyword-matched dependency
  (plus matching reference): 438/439 active skills now have two dependencies
  (one intentional AD anchor has one), 3,716 dependency edges, live DB synced
  (3,289 skills, 0 invalid, 0 warnings, 750 informational optional-tool notes).
- Added corpus-wide skill retrieval benchmark
  (`scripts/benchmark_skill_retrieval.py`,
  `benchmarks/results/skill-retrieval-quality.json`): 54 sampled active skills;
  title top-1/top-5/MRR 1.000, trigger top-1 0.9815/top-5 1.000/MRR 0.9907.
- Evaluation dataset expanded from 31 to **33 cases** (frontier 16→18) with two
  multi-hop fixtures (VoIP/archive/correlation, TPM+cloud/archive/correlation).
  Final isolated runs: full **33/33 recovery, 103 executed, 0 unnecessary,
  mean 11.03 s**; frontier **18/18, 54 executed, 0 unnecessary, mean 11.09 s**.
  Real-corpus 16-case automated-source replay:
  `benchmarks/results/corpus-evaluation-automated-16.json` (**7/16 strong
  (43.75%), 8/16 exact (50%), 16/16 classification**).
- Tests: **449/449 passing** after adding gap techniques/placeholder/classifier/
  worker-thread, sync-fingerprint, lite-profile, model-review, parallel-branch,
  and evaluation tests; catalog remains 319 tools (102 core / 103 deferred
  visible).

### Added

- `skill_manager.py` with structured skill metadata (`version`, `level`,
  `depends_on`, `references`, `evaluation_status`), dependency resolution with
  cycle/missing detection, validation (instructions, duplicates, broken
  references, missing tools/alternatives), hierarchy views, dynamic
  multi-category activation with evidence terms, and weak-skill analysis.
- MCP tools: `skill_manager_status`, `skill_validate`, `skill_activate`,
  `skill_dependencies`, `skill_hierarchy`, `skill_weaknesses`.
- `capabilities.py`: cached binary/Python-module capability inventory with
  fixed version probes, alternative tool maps, install guidance, host resource
  snapshot, and resource-aware adaptive budget recommendations.
- MCP tools: `tool_capabilities`, `tool_alternatives`, `resource_status`,
  `adaptive_budget`; `start_autonomous_solve(adaptive=true)`.
- `model_router.py`: configurable model profiles, task/category/complexity
  requirement vectors, capability/context/cost/outcome scoring, declared
  fallback chains, and `model_outcomes` DB telemetry; planner strategy now
  includes advisory `recommended_budget` and `model_route`.
- MCP tools: `model_router_status`, `route_model`, `record_model_outcome`;
  example config at `config/model_profiles.example.json`.
- `evaluation.py` + `scripts/run_evaluation.py`: local evaluation dataset
  (initially 11 cases, later expanded to 15 with the hard tier) across PWN/forensics/reverse/web/crypto/OSINT/misc/stego plus
  hybrid/unknown/multi-stage; metrics for flag recovery, category accuracy,
  skill/technique selection, stage completion, evidence quality, recovery
  probe, tool efficiency, failure analysis, weak skills, JSON/Markdown reports,
  and baseline comparison. Manifest at `evaluation/dataset.json`.
- MCP tools: `evaluation_cases`, `run_evaluation_suite`, `evaluation_report`.
- Metadata-filtered retrieval: `PlaybookStore.search`, `search_multi`,
  `retrieve_for_challenge`, and knowledge search tools accept `filters`
  (`technique`, `difficulty`, `architecture`, `protections`,
  `required_tools`, `source_type`, `verified`, `validation_status`,
  `min_validation`, `tags`); normalized playbooks preserve those fields.
- Planner now uses `SkillManager.activate` for retrieved skills (dependency
  closure + score reasons + missing tools).
- New tests: `test_skill_manager.py`, `test_capabilities_resources.py`,
  `test_model_router.py`, `test_retrieval_filters.py`, `test_evaluation.py`.
- Docs: `docs/SKILL_MANAGER.md`, `docs/AGENT_CAPABILITIES.md`,
  `docs/EVALUATION.md`, `evaluation/README.md`.

### Gap-closure additions

- Hard evaluation tier: `hard-crypto-xor`, `hard-crypto-rsa-fermat`,
  `hard-web-jwt-claims`, `hard-reverse-charcode` (initial 15 cases total, later
  expanded to 31 with the 16-case `frontier` tier; `--tier hard`).
- Planner reserves `triage.files`/`scan.raw`/`scan.strings` under tight budgets;
  evaluation unnecessary-technique metric is category-aware. Full evaluation:
  initial 15/15 strong recovery, category/skill/technique/stage/evidence/
  recovery all 1.0, **0 unnecessary techniques** (was 35.56%).
- `scripts/curate_skills.py`: idempotent metadata curation; applied to 3,122
  skill files (100% coverage for version/level/depends_on/references/dates/
  evaluation_status, 3,116 dependency edges, 0 missing dependencies, 0 invalid
  skills) and created 9 category `SKILL.md` guides.
- Approved tool installation: `CapabilityManager.install_tool` +
  `install_tool` MCP tool; dry-run by default, allow-listed apt/pip/gem recipes,
  requires `approve=true` + `CTF_HUNTER_ALLOW_TOOL_INSTALL=true`, argv-only,
  timeout/sanitized env, post-install verification and `installed_tools.json`
  recording; new tests cover gates/verification/failures.
- Real-provider model benchmark harness: `model_benchmark.py` +
  `scripts/benchmark_models.py` + `benchmark_model_profiles` MCP tool;
  OpenAI-compatible/Ollama HTTP calls, fallback chains, accuracy/latency/token/
  cost metrics, `model_outcomes` persistence; mocked local HTTP tests and
  `benchmarks/results/model-benchmark-local-mock.json` (real provider credentials
  are operator-configured and not present in this environment).
- Test count before frontier pass: 413/413; final **437/437 passing** (tests
  added across the v0.7 layer and gap-closure passes). Tools: 319.

### Final gap-closure and frontier pass

- Adaptive multi-stage waves: engine reserves budget for evidence-driven waves
  (default 1, `CTF_HUNTER_ADAPTIVE_WAVES`; 3 with `start_autonomous_solve(full_power=true)`).
  Waves register technique-derived files as artifacts, rescan/extract/scan them,
  harvest intermediate secrets, run correlation, promote evidence-backed
  candidates, and replan with non-flag evidence terms + attempted-technique
  exclusion so new skills can activate from findings.
- New tools: `record_intermediate_secret`, `list_intermediate_secrets`,
  `call_deferred_tool`, `record_stage_state`, `list_stage_state`
  (tools: 319 total).
- Skill corpus cleanup: `scripts/clean_skills.py` applied to all 3,131 skill
  files — 257 duplicate names disambiguated, 1 missing trigger inferred, 3,122
  guide references added, 389 unavailable tool mentions moved to
  `optional_tools`; validation warnings reduced to 0 (388 informational
  optional-tool entries, 100% metadata coverage, 0 missing dependencies).
- Retrieval performance: per-field search result cache keyed to DB/WAL stamps,
  SQLite cache/mmap pragmas, schema-init cache, and `fast=True` planner
  retrieval path; repeated retrieval warm cache 3.4 s → ~0.005 s and cold fast
  retrieval ~12 s → ~2.6 s.
- Deferred MCP tool profile: `CTF_HUNTER_TOOL_PROFILE=deferred` exposes 102
  tools (102 core + validated `call_deferred_tool`) instead of 319; hidden tools
  remain searchable (`deferred: true`) and callable through the proxy, while
  explicit hide patterns/internal tools stay unreachable.
- Sandboxed analyzers (`analyzer_sandbox.py`, `CTF_HUNTER_ANALYZER_SANDBOX=auto|strict|off`):
  trusted analyzer binaries run in the disposable solver image with read-only
  root/workspace, dropped capabilities, `--network none` by default, and only
  explicit output dirs writable. Wired into TechniqueContext (tshark,
  readelf/objdump/file/strings, git, zsteg/zbarimg/steghide/binwalk, exiftool,
  fls), pcap/TLS/disk/registry helpers, PDF/document tools, Volatility3,
  geolocation/timeline, stego extras, and pwn_ops static analyzers; isolation
  status/counters exposed in `get_server_status().isolation`; pcap regression
  passes in sandbox (updated legacy `bootp.*` fields to `dhcp.*` for TShark
  4.0/4.4 compatibility).
- New generic techniques: `crypto.aes_seed_oracle` (nested known-plaintext AES
  seed brute force + PKCS#7 decrypt) and `stego.indexed_palette_mask`
  (concatenated PNG streams, palette-index mask noise filtering, multi-scale
  OCR, digit-ordered 4-char chunks), plus signal-aware planner boosts from
  description/attachment text.
- Real-artifact corpus replay improved (restricted offline budgets):
  automated-source selection **4/8 strong (50%)** vs 2/8 before; newest-hard
  selection **3/8 strong (37.5%)** vs 1/8 before. Full-power automated report
  confirms 4/8 strong. Reports: `benchmarks/results/corpus-evaluation.json`,
  `corpus-evaluation-automated.json`,
  `corpus-evaluation-automated-full-power.json` (flags masked; one
  `recovered_any` case comes from description text leakage).
- Model benchmark: added Anthropic-compatible `/v1/messages` API style,
  OpenCode provider/model discovery (`--from-opencode`), and secret redaction.
  Live attempt against the configured Laalaa gateway is recorded in
  `benchmarks/results/model-benchmark-opencode-live.json`; it discovered the
  profile and reached the API but received `HTTP 401: This API key has expired`,
  so no live model-quality result is claimed. Mock-tested OpenAI/Ollama/
  Anthropic paths remain verified.
- `scripts/clean_skills.py`: idempotent skill corpus cleanup (duplicate name
  disambiguation, trigger inference, category-guide references, optional tool
  partitioning, zero-warning validation).
- Research-driven skill import, two passes (`docs/SKILL_RESEARCH_UPGRADE.md`):
  **96 curated skills** adapted from public MIT/Apache-2.0 Agent Skills
  repositories — first pass 56 from `ljagiello/ctf-skills`,
  `zhaoxuya520/reverse-skill`, `mukul975/Anthropic-Cybersecurity-Skills`,
  `NoorQureshi/security-skills`, `SnailSploit/Claude-Red`,
  `transilienceai/communitytools`, `DsokeyyV/web-vuln-skills`,
  `OSINT-Forge-Community/osint-forge-skills`, `BountyForge-xyz/pwn-skill`;
  second pass 40 from `trilwu/secskills`, `Cristallin2006/DSH-CTF-Mode`,
  `evertrustai/claude-hunter`, `gl0bal01/malware-analysis-claude-skills`,
  `elementalsouls/Claude-OSINT`, `D4rkDr4gon/security-agent-skills`,
  `awarexone/web3-bug-bounty-hunting-ai-skills`, `DarkNavySecurity/web3-skills`,
  `omermaksutii/RugProof`, `openrec0n/cloak`, `NULL200OK/null200ok-bug-bounty-skill`.
  Coverage adds multi-stage engagement state/ledger, sustained vulnerability
  research orchestration, binary input/vuln screening, unpack/integrity
  reconstruction, source taint audit, malware triage/dynamic/sandbox evasion,
  C2 protocol/detection engineering, phishing/email, Windows/Linux endpoint
  DFIR, shellcode/stager analysis, cloud IR, detection rule authoring, external
  attack-surface/cloud-SaaS-IdP OSINT, exposure risk, AI extraction/inversion/
  agentic-MCP/RAG-multimodal abuse, Web3/DeFi/Foundry/client/rule audit,
  AWS/STS, EKS/GKE/AKS, serverless/CI-CD OIDC, hardened containers, MCP tool
  auditing, secrets/supply chain, webshell hunting, MSSQL/Exchange/SCCM/GPO/
  ADIDNS/ADFS chains, format-string/ORW-SROP/TOCTOU pwn, Go/Rust/macOS/iOS
  reversing, bug-bounty workflow, and business-logic state machines.
  `Skill`/`SkillStore`/`SkillManager` preserve `source_url`/`source_license`
  attribution; all new skills validate with **0 errors, 0 warnings** and are
  self-contained CTF Hunter workflows without copied external scripts.
- Third research pass — **40 non-GitHub documentation/standards skills**
  (`source_type: documentation`, `source_license: Reference-documentation`),
  original workflow syntheses from PortSwigger Web Security Academy, OWASP
  GenAI/LLM Top 10, NIST IR 8428/CISA ICS, IETF RFC 9000/9001/8998/7836,
  Linux kernel docs, Microsoft Learn/Entra/Open Specifications, ChipWhisperer
  docs, IACR ePrint/Black Hat white-box and DirtyPipe/DirtyCred research,
  OpenZFS/Btrfs/XFS/F2FS docs, LOLBAS/MITRE ATT&CK, NOAA solar
  calculations/Copernicus, RIPEstat/RIPE RIS/CAIDA BGPStream/OpenSky, Project
  IceStorm/Trellis, NXP/Proxmark RFID research, GPS.gov GNSS docs, Python
  marshal/dis/pickle/PyYAML docs, Apple developer docs, Frida docs, Google
  Cloud IAM docs, Docker/OCI image docs, Wireshark Wi-Fi docs, Bluetooth SIG
  Core docs, Linux audit/eBPF docs, ETSI/LoRa Alliance docs, and ADCS
  ESC15/DPAPI guidance. Adds WebSocket CSWSH, cache poisoning/deception,
  clickjacking, password-reset/MFA, web LLM injection and OWASP LLM01-10,
  LFSR/BM, power side-channel, white-box DCA/DFA, non-AES block ciphers,
  homomorphic crypto, DirtyPipe/DirtyCred, userfaultfd/FUSE races, eBPF
  verifier, Windows kernel drivers, OT/ICS pcap, ZFS/Btrfs/XFS/F2FS,
  QUIC/HTTP-3, LOLBAS, CAN/UDS, ADS-B/AIS, shadow chronolocation, BGP/passive
  DNS, FPGA bitstreams, Python bytecode, RFID/MIFARE, GNSS/UBX, ADCS ESC15,
  coercion/relay, DPAPI/LSA, Frida Android, iOS Mach-O/ObjC/Swift, GCP
  IAM/metadata, Entra PRT/Graph, Docker/OCI layers, Wi-Fi/PMKID, BLE/GATT,
  auditd/eBPF traces, SDR DVB/P25/LoRa/ACARS, and Python pickle/PyYAML.
  All 136 researched skills are ingested in live `knowledge.db` (3,264 docs).
- Fourth research/tooling pass — **25 additional non-GitHub documentation/
  standards skills** (65 documentation syntheses + 96 GitHub = 161 researched):
  VoIP SIP/RTP/RTCP/STUN/TURN, WebRTC/TURN SSRF, ROS2/DDS, MAVLink drones,
  DoIP/SOME-IP/LIN/FlexRay, Zigbee/Thread/Matter/Z-Wave, TPM 2.0 measured boot,
  Secure Boot/TrustZone/TEE/AVB, XNU/iOS/Android kernels, PowerPC/SPARC,
  AVR/Xtensa/ESP32, SMB3/Kerberos/IPsec decryption, DICOM/HL7/FHIR,
  printer/NVRAM/embedded flash, WebAuthn/FIDO2, GraphQL federation/gRPC
  reflection, browser sandbox/Mojo/JIT, XMSS/LMS/SPHINCS+, zkVM/threshold MPC,
  PQC implementation side-channels, OCI/Alibaba IAM/metadata, Cloudflare
  Workers/Firebase/Supabase, and MQTT/CoAP/AMQP. Every researched skill now
  carries a second keyword-matched curated dependency. Live DB: 3,289 skill
  docs, 65 `source_type=documentation`, 161 `source_url`-attributed.
- Attack-tree scheduler: new `attack_tree.py` + `attack_tree_plan` MCP tool
  builds a bounded tree from parent/child hypotheses and typed stage-state
  proofs, blocks descendants of refuted branches, ranks frontier branches,
  exposes proof gates/next actions, emits synthetic seed branches for empty
  trees, and steers evidence-backed adaptive waves in the orchestrator. Tests:
  `tests/test_attack_tree.py`.
- Independent verification reviewer: `review_candidate` inside `verify()` now
  re-hashes attachment refs, verifies candidate byte offsets, distinguishes
  artifact/derived/platform evidence from description/hint leaks, records
  `independent_review` verdict/followup checks in verification/candidate
  evidence, and emits review-followup investigation events in the orchestrator.
- Solver image gap tooling appended to `docker/solver/Dockerfile`: tesseract
  eng+khm OCR, rizin 0.9.1 static + radare2/r2 wrappers, 7z, stegseek,
  cryptsetup/dislocker/libbde/libfvde/libluksde, whois/dig, adb, jumbo John
  + 2john helper symlinks, impacket/frida-tools/certipy-ad/google-auth/
  pytesseract/py7zr with websockets compatibility restored. Image verified
  with all commands/imports; capabilities/preflight inventories updated.
- Evaluation expansion: 16 new `frontier` fixtures (31 cases total) covering
  VoIP/ICS/filesystems/Wi-Fi/containers/WebAuthn/pickle/PQC/white-box/browser/
  macOS/Android/ROS-MAVLink/TPM/GCP; builders now parameterized by expected
  flag; `--allow-network` opt-in added to evaluation and corpus replay; new
  frontier-tier unit test. Retrieval benchmark expanded to 15 topics (60→30
  docs after prune, 1.0 recall/MRR, 0 duplicate slots) and saved under
  `benchmarks/results/retrieval-quality.json`.
- Typed cross-stage state store: new `stage_state` SQLite table (schema v3) and
  `record_stage_state` / `list_stage_state` MCP tools with kinds
  (`scope`/`credential`/`key`/`token`/`cookie`/`artifact`/`path`/`session`/
  `capability`/`finding`/`hypothesis`/`proof`/`note`/`other`), statuses
  (`unverified`/`supported`/`verified`/`refuted`/`superseded`), proof-gated
  verification, value-preserving updates, adaptive-wave evidence injection,
  resume summaries, redacted investigation exports, and tests
  (`tests/test_stage_state.py`). Tools: 319 total (102 core; 103 visible in
  deferred profile, 216 hidden).
- Tests: added `tests/test_researched_skills.py`; final corpus **3,289**
  indexed, **439** active, levels **2,826 technique / 454 advanced / 9 category**,
  3,439 dependency edges, 0 missing deps, **0 invalid, 0 warnings**, 750
  informational optional-tool entries, **161 researched skills** (96 GitHub
  MIT/Apache-2.0 + 65 documentation syntheses). Documentation:
  `docs/SKILL_RESEARCH_UPGRADE.md`.
- Tests: new `tests/test_adaptive_multistage.py`, `test_skill_cleanup.py`,
  `test_aes_seed_oracle.py`, `test_stego_palette.py`,
  `test_analyzer_sandbox.py`, `test_deferred_tools.py`,
  `test_researched_skills.py`, `test_stage_state.py`, `test_attack_tree.py`,
  plus expanded `test_model_benchmark.py`/`test_tool_catalog.py` and
  `test_evaluation.py`/`test_retrieval_quality.py`. Final suite:
  **437/437 passing**; catalog 319 tools. Full evaluation after cleanup
  (31 cases = 15 core + 16 frontier): **31/31 recovery, 1.0 strong/category/
  skill/technique/stage/evidence/recovery, 97 executed techniques, 0
  unnecessary, mean 11.72 s**; frontier tier alone: **16/16, 48 executed, 0
  unnecessary, mean 12.00 s**. Automated corpus replay: **50% strong (4/8),
  62.5% exact, 75% classification, mean 18.98 s**.

## 0.6.0 — 2026-12-19

### Added

- `writeup_registry` table and registry-aware `ingest_writeup` /
  `ingest_writeup_batch`: dedupe by canonical URL (tracking params/fragments
  stripped) and body content hash; same-path re-ingest stays an `updated`.
  Front matter can supply `url`, `category`, and `event_id`.
- `category="auto"` for write-up ingestion (shared keyword classifier);
  precedence is explicit category > front matter > parent category folder >
  classifier.
- Registry tools: `lookup_writeup`, `writeup_registry_stats`,
  `rebuild_writeup_registry` (idempotent backfill for existing databases).
- `ingest_jobs` table + `list_ingest_jobs` / `get_ingest_job`. Write-up batches,
  folders, GitHub repositories/accounts, and source syncs record owner
  (`user@host:pid/thread`), counters, progress, and stale heartbeats (>2h).
  `get_ingestion_status` includes registry stats and active/recent jobs.
- `search_tool_catalog` (live MCP registration lookup),
  `docs/TOOL_CATALOG.generated.md`, and `scripts/generate_tool_catalog.py`.
  `record_execution` is marked deprecated with `replaced_by`;
  `CTF_HUNTER_HIDE_DEPRECATED_TOOLS=1` hides deprecated aliases.
- `prune_writeup_duplicates(dry_run=true, confirm=false)` removes documents/FTS
  rows for duplicate-content sources (dry run default; canonical prefers URL
  owner, more chunks, oldest) and marks registry rows with `duplicate_of`.
- Empty-registry auto-backfill on startup (one-time claim in `knowledge_meta`,
  background `ingest_jobs` entry, retryable after failure, disabled with
  `CTF_HUNTER_AUTO_REGISTRY_BACKFILL=0`).
- Hybrid write-up classifier: high-signal keyword scorer
  (`classifier.score_writeup_text`) plus a compact local logistic-regression
  model (`classifier._score_model_text`,
  `writeup_category_model.json`, 5,026 TF-IDF unigrams / 8 classes / ~432 KiB,
  stdlib-only inference). Strong keyword evidence (score >= 14) wins; otherwise
  the model decides. Curated benchmark (`tests/fixtures/writeup_category_bench.json`)
  is 29/29; on a held-out 25% split of the 2,493-file proxy set the deployed
  policy reaches 78.0% accuracy (keyword 71.8%, model-only 80.6%), 70% non-misc
  recall, and 18% misc false positives (keyword 24%). Training script:
  `scripts/train_writeup_classifier.py`.
- Tool visibility policy: `_skill_status` hidden by default
  (`CTF_HUNTER_EXPOSE_INTERNAL_TOOLS=1` restores), plus
  `CTF_HUNTER_HIDE_TOOLS`, `CTF_HUNTER_HIDE_TOOL_PATTERNS`, and the curated
  `CTF_HUNTER_TOOL_PROFILE=core` surface (~80 orchestration/knowledge tools).
- Retrieval-quality benchmark (`retrieval_benchmark.py`,
  `scripts/benchmark_retrieval_quality.py`): 40→20 indexed docs after prune,
  recall@5 and MRR preserved at 1.0, search latency 1.59→1.31 ms.
- `scripts/generate_tool_catalog.py` now audits tool references in both
  `docs/TOOLS.md` and `AGENTS.md`; `search_tool_catalog` reports hidden tools.
- `classifier.score_text` public keyword scorer.
- Tests: `tests/test_writeup_registry.py`, `tests/test_writeup_classifier.py`,
  `tests/test_retrieval_quality.py`, `tests/test_tool_catalog.py`.

### Changed

- `ingest_writeup` returns `status`, `duplicate`, `duplicate_of`, `category`,
  `registry`, and `job_id` in addition to the existing fields.
- `ingest_writeup_batch` returns `ingested` (new/updated files), `skipped`,
  `duplicates`, `job_id`; duplicate files no longer re-index.

## 0.5.0 — 2026-12-19

Persistent multi-stage investigation engine, upgraded flag detection, resume,
failure analysis, and ARTEX-inspired specialist profiles. No existing tool was
removed; all 0.4.7 tests still pass.

### Added — investigation engine

- New `ctf_hunter_mcp/investigation.py` (`InvestigationEngine`) with four
  SQLite tables created idempotently by `SCHEMA`: `artifacts`,
  `artifact_edges`, `hypotheses`, `investigation_events`.
- `bootstrap`: registers attachments, fingerprints kind/MIME/entropy/embedded
  signatures/archive listing, safely extracts nested ZIP/TAR/GZIP artifacts
  with parent→child `extracted_from` edges (bounded depth/count), indexes
  embedded decoy claims before scanning, and seeds category/artifact-kind
  hypotheses.
- `scan_pending` / `scan_artifact`: scans discovered/errored artifacts with
  artifact-bound evidence (`type="artifact"`), verification, then automatic
  fragment reconstruction. It is also invoked by the autonomous engine at run
  start.
- `reconstruct_fragments` + `reconstruct_flag_fragments`: bounded,
  deterministic reassembly of split flags from `PREFIX{part`, `part}`, and
  part-line tokens; only values matching a configured flag pattern are kept.
- `correlate`: finds shared URLs/IPs/domains/emails/hashes/JWTs/usernames
  across artifacts, stores `correlation:<kind>` findings and `shares_*` edges.
- Hypotheses: `list_hypotheses`, `add_hypothesis`, `update_hypothesis`,
  `rank_hypotheses`; statuses `open/supported/refuted/confirmed`, evidence and
  linked techniques, ranking by evidence/status/untried techniques.
- Investigation tools: `investigation_bootstrap`, `investigation_status`,
  `investigation_artifact_graph`, `investigation_scan_artifacts`,
  `investigation_reconstruct_fragments`, `investigation_correlate`,
  `investigation_overlooked_evidence`, `investigation_next_actions`,
  `investigation_failure_analysis`, `investigation_resume_state`,
  `investigation_export`, and `run_technique`.
- `investigation_failure_analysis` classifies failed/timeout steps
  (`timeout`, `missing_dependency`, `authorization_or_network_boundary`,
  `bad_input_or_format`, `execution_error`) and proposes alternative registered
  techniques.
- `run_technique` executes one registered technique synchronously with explicit
  `allow_network`/`allow_execution` opt-ins, seals the context on timeout,
  persists results, and updates linked hypotheses.
- `investigation_export` writes reproducible
  `evidence/investigation.json` and `reports/investigation-<id>.md`.
- `analyze_challenge` now returns an `investigation` summary; autonomous run
  progress includes bootstrap data, checkpoints, hypothesis updates, and a
  final investigation summary.

### Added — resume, recovery, and failure handling

- `start_autonomous_solve(resume=true)` skips techniques already completed
  successfully on the same evidence (`steps.dedup_key`, status `ok`) while
  dead-end rules still skip failed approaches.
- Every autonomous run records `checkpoint` events in `investigation_events`;
  bootstrap/technique/verification/resume events form an auditable history.
- `investigation_resume_state` reports active/latest/interrupted runs,
  completed and failed techniques, pending artifacts, open hypotheses, and next
  actions.
- `get_server_status` now reports `tool_health` (available/missing local
  tools), investigation feature flags, and specialist profile status.

### Added — flag detection upgrades

- Configurable extra flag regexes via `CTF_HUNTER_FLAG_PATTERNS` (newline
  separated); all scan/technique/extract paths use challenge regex + extras.
- New decoders in `flags.decode_text`: `\x`/`\u`/`\U`/octal escapes,
  generalized HTML entities, ROT47, and reversible strings.
- Obfuscation normalization strips zero-width characters and NFKC-folds
  full-width/compatibility forms; adds a UTF-8 byte pass for zero-width flags.
- Every candidate now carries explicit `transform_history`.
- `scan_file` streams files larger than 48 MiB in 32 MiB chunks with 1 MiB
  overlap to bound memory.
- `verification.verify` accepts `artifact` evidence as strong provenance;
  `flags.scan_file` merges UTF-8/UTF-16/raw passes.
- Fixed a decoy false-positive class: `leads.extract_decoys` now requires
  explicit instruction language after stripping flag-shaped substrings, so
  legitimate words such as `analyst`, `triage`, or `flag` inside artifacts no
  longer mark the real flag as an embedded decoy.

### Added — specialist profiles (ARTEX-inspired)

- `CTF_HUNTER_SPECIALIST_PROFILE_FILE`: optional administrator-owned JSON
  profile file, authoritative for specialist `command`, `args`, `env`,
  `env_from`, `cwd`, `enabled`, and timeouts; re-applied on `reload_config()`.
- Profile env keys are validated; credential-style (`*_KEY`, `*_TOKEN`,
  `*_PASSWORD`, `*_SECRET`) and `CTF_HUNTER_*` names are refused. Invalid or
  unsafe profiles disable the specialist and report `profile_error` instead of
  falling back to the config command.
- `list_specialists` now includes profile status.

### Configuration

- New settings: `CTF_HUNTER_FLAG_PATTERNS`,
  `CTF_HUNTER_INVESTIGATION_ENABLED`,
  `CTF_HUNTER_INVESTIGATION_MAX_DEPTH`,
  `CTF_HUNTER_INVESTIGATION_MAX_ARTIFACTS`,
  `CTF_HUNTER_SPECIALIST_PROFILE_FILE`. See `.env.example`.

### Tests and benchmarks

- New `tests/test_flags_upgrade.py`, `tests/test_investigation.py`, and
  `tests/test_specialist_profiles.py` (19 tests) covering escapes/ROT47/
  reverse/zero-width/full-width flags, extra patterns, fragment reconstruction,
  streaming boundary scans, archive recovery, artifact graph/extraction,
  correlation, hypotheses, `run_technique`, decoy rejection, corrupted
  artifacts, failure analysis, resume skipping, checkpoints, exports, and
  profile policy.
- Tool count: 272 → 289. Full test suite passes (338 existing + 19 new = 357).
- Fixed 18-case suite after upgrade: solve rate 18/18, strong candidates 18/18,
  duplicate calls 0, repeated dead ends 0 (`benchmarks/results/after-investigation-upgrade.json`).
- New investigation benchmark: 6/6 fixture detections vs 2/6 shallow baseline,
  0 false positives vs 1, 5/5 multi-stage checks, resume and failure
  classification successful (`benchmarks/results/investigation-benchmark.json`).
  See `docs/AUDIT_ARTEX_COMPARISON.md` for the complete comparison and caveats.

## 0.4.7 — 2026-12-09

Security and reliability hardening from the MCP boundary audit. No tool was
removed; several defaults changed to fail closed.

### Security

- Active web tools (`web_fuzz`, `sqlmap_scan`, `ssti_probe`) now require
  `allow_network=true` **and** a URL that matches the challenge target. New
  `allow_unlisted` / `allow_private` opt-ins, and metadata/link-local addresses
  are always refused. See `ctf_hunter_mcp/scope.py`.
- `ssti_probe` no longer sends command-execution payloads by default;
  `exploit=true` is required.
- `browser_automation`, `BrowserRunner.run`, and `run_playbook_step` default to
  `network="none"` instead of `"host"`.
- Host-side child processes (skill fallback, `local_oracle`, campaign solver)
  receive a minimal environment. Credentials are no longer inherited; see
  `ctf_hunter_mcp/envsafe.py`.
- A failed skill sandbox no longer silently downgrades to host execution.
  `skill_host_fallback` defaults to `false`.
- Campaign `solver_command` refuses inline shell evaluation (`sh -c`).
- Archive extraction enforces the decompressed-size cap on bytes written for
  zip, tar, and gzip, and raises instead of silently truncating.

### Reliability

- `runs` has a partial unique index: at most one active run per challenge, and
  `Database.claim_run` claims that slot atomically.
- Stage identity is campaign-scoped (`UNIQUE(campaign_id, stage_index)`) with an
  in-place migration; a second campaign no longer overwrites the first.
- Campaigns left `running` by a previous process are marked `interrupted`;
  `campaign_stop` can stop a persisted campaign; `campaign_status` and
  `list_campaign_stages` resolve the challenge from a campaign id.
- Dry-run stages now record their campaign id.
- Timed-out techniques have their context sealed so late candidates, findings,
  and artifacts are refused instead of written into a finished run.
- Phase 1 honours stop requests, the time budget, and the remaining technique
  budget before dispatching parallel workers.
- The knowledge database uses WAL, `busy_timeout`, and a connection timeout,
  matching the main database.

### Tests and docs

- New `tests/test_security_boundaries.py` and `tests/test_reliability_gaps.py`
  (32 tests) covering every item above.
- README documents a reproducible fresh-checkout install; `pytest-asyncio` loop
  scope is pinned; CI runs the suite.

## 0.4.6 — 2026-12-04

### Added

- `pyinstaller_extract`: PyInstaller CArchive parsing, PYZ extraction, pyc
  reconstruction, and script decompilation.
- `php_filter_chain`: LFI-to-RCE filter-chain generation with the published
  base64/iconv conversion table, verified by local PHP include.
- `sstv_decode`: SSTV image decoding from WAV/MP3 with OCR.
- `prefetch_triage`: Windows Prefetch execution history via libscca.
- `web3_rpc` / `web3_info` / `web3_contract` / `web3_decode_calldata`:
  Ethereum JSON-RPC, contract/storage, and calldata inspection.
- Tests and preflight coverage for `sstv`, `pyscca`, and PHP.

## 0.4.5 — 2026-12-04

### Added

- `gopher_url`: percent-encoded gopher:// SSRF payload builder.
- `ws_probe`: WebSocket connect/send/receive transcript.
- `sqlite_triage`: arbitrary SQLite table/schema/preview/flag inspection.
- `lnk_triage`: Windows .lnk shortcut metadata parser.
- `usb_hid_decode`: USB HID keyboard pcap decoder.
- `pcap_tls_decrypt`: TLS keylog decryption and HTTP object export.
- `binary_buildinfo`: compiler, Go module, build ID, and packer metadata.
- `one_gadget`: libc one-gadget offset finder.
- Tests and preflight checks for the new tools (`pylnk3`, `one_gadget`).

## 0.4.4 — 2026-12-04

### Added

- `hash_crack` / `crack_file`: John the Ripper for raw hashes and encrypted
  zip/rar/7z/PDF/office/KeePass files, plus automatic extraction.
- `payload_library`: curated SQLi/SSTI/LFI/SSRF/XXE/cmdi/upload/JWT/NoSQL/XSS/
  PHP/deserialization payloads.
- `web_fuzz` / `sqlmap_scan` / `ssti_probe`: ffuf, sqlmap, and SSTI probing.
- `js_analyze`: endpoint, secret, JWT, source-map, and flag extraction from
  HTML/JS bundles.
- `decompile_managed` / `wasm_triage` / `unpack_binary`: jadx/javap,
  ilspycmd, pycdc/uncompyle6, wasm2wat, and UPX unpacking.
- `disk_triage` / `disk_extract` / `evtx_triage` / `registry_triage`:
  SleuthKit image triage, python-evtx parsing, and RegRipper highlights.
- `browser_triage` / `email_triage` / `document_triage`: browser SQLite, .eml,
  and PDF/Office triage.
- `image_layers` / `audio_spectrogram` / `stegseek_crack` / `dtmf_decode`:
  bit planes and channels, spectrogram rendering, steghide passphrase
  cracking, and DTMF keypad decoding.
- `classical_crack` / `ecdsa_nonce_reuse`: affine/Vigenere/rail-fence solving
  and ECDSA/DSA nonce-reuse key recovery.
- `rsa_batch_gcd`: factor moduli that share a prime and decrypt matching
  ciphertexts.
- `memory_triage`: Volatility 3 plugin runs for memory images.
- `readiness_report` and `scripts/preflight.py`: one-shot pre-competition
  environment check (binaries, modules, wordlists, Khmer OCR, toolkit, solver).
- End-to-end tests for the new web, crypto, reverse, forensics, stego, and
  cracking tools.

## 0.4.3 — 2026-12-04

### Added

- `http_session_start` / `http_request` / `http_parallel` / `http_session_list`
  / `http_session_close`: cookie-preserving HTTP sessions, multipart uploads,
  and concurrent request fan-out for web challenges.
- `barcode_decode`: zbarimg QR/barcode decoding.
- `jwt_inspect` / `jwt_crack` / `jwt_forge`: JWT claims, weak HMAC secrets, and
  `alg=none`/HMAC forging.
- `rsa_attack`: p/q/phi/d recovery, small-e roots, Fermat, Pollard p-1/rho,
  Wiener, common-modulus, and Hastad broadcast attacks.
- `xor_crack`: repeating-key XOR recovery.
- `hash_extend`: MD5/SHA-1/SHA-256 length extension.
- `aes_crypt`: AES modes, PKCS#7, and ECB block analysis.
- `lcg_recover` / `mt19937_clone`: LCG parameter recovery and MT19937 cloning.
- `khmer_decode` / `khmer_transliterate` / `khmer_lexicon` / `khmer_status`:
  Khmer-only OCR, transliteration, and Cambodian slang lookup.

## 0.4.2 — 2026-12-04

### Added

- Live ECDH confirmation-oracle toolkit: `ecdh_oracle_attack` and the
  `crypto.ecdh_oracle` technique parse the curve, search the fixed confirmation
  tag, generate small-order invalid-curve points with Sage, recover `d mod r`,
  CRT the static key, and submit `settle`.
- `tag_search` for keyed confirmation hashes: order-2 known plaintext,
  word lists, and hashcat-style masks.
- `service_classify` and `probe_target(send_first=true)` support request-driven
  JSON-line protocols that print no banner.
- `target_health` detects HTTP 400/404 proxy fallbacks, expired/banned
  instances, and returns exponential backoff.
- `challenge_lead_search` builds queries from a network-only challenge and
  searches public GitHub/Sourcegraph; results remain untrusted leads.
- Automatic service-acceptance detection in `run_solver`, `run_skill`, and the
  ECDH wrapper; `verify_service_flag` can extract a settled flag from a raw
  transcript.
- `get_server_status` reports source drift and `restart_required` when code
  changed after the running process started.
- Executable live-target skill `crypto-ecdh-confirmation-oracle`.
- End-to-end ECDH oracle tests with a toy desk, tag search, CRT, settle,
  request-driven probing, and HTTP-fallback health detection.

## 0.4.1 — 2026-12-04

### Added

- Photo-geolocation toolkit: `geo_scene_report`, `geo_exif`, `geo_ocr`,
  `geo_reverse_image`, `geo_corridor_scan`, `geo_tile_mosaic`, `geo_geocode`,
  `geo_reverse_geocode`, `geo_pluscode`, `geo_format_flag`, `geo_parse_flag`,
  `geo_streetview`, `geo_mapillary`, `geo_vlm`, `geo_osm_features`, and
  `geo_browser_pivot`.
- `osint.image_geolocation` automatic technique: EXIF/GPS, capture-time sun
  heading, Khmer-capable OCR, coordinate hints, and a corridor scan when GPS is
  present.
- OSM Overpass corridor matcher for transmission towers near roads near
  waterways, with cached retries across multiple endpoints.
- Esri/OSM/CARTO/OpenTopo tile mosaics with marker overlays and a tile budget.
- Optional Google Vision/Bing reverse image search, Google Street View,
  Mapillary, and OpenAI-compatible/Ollama VLM integrations.
- Playbook `photo-geolocation-powerline-canal` and upgraded executable skills
  `osint-geolocation-photo` / `osint-reverse-image-visual`.
- `docs/GEOLOCATION.md` with provider keys, workflow, and limitations.

### Changed

- `geo_scene_report` defaults to English full-image OCR for speed; Khmer OCR is
  available on a rectified sign crop.
- The browser fallback reports captchas/`needs_interaction` instead of claiming
  a visual match.

## 0.4.0 — 2026-12-04

### Added

- First-class pwn recon loop: `pwn_plan`, `pwn_seccomp`, `pwn_libc_profile`,
  `pwn_libc_cache`, `pwn_gadgets`, `pwn_orw_chain`, `pwn_heap_sim`,
  `pwn_crash_triage`, and `record_artifact_recovery`.
- `pwn_libc_profile` resolves the real remote libc from a leak, parses the
  in-memory dynsym, records `main_return_candidates`, scans gadgets, and caches
  the build id/image under `~/.local/share/ctf-hunter-mcp/libc_profiles/`.
  `pwn_libc_cache(leak=...)` reuses a cached profile when the leak low 12 bits
  match, after an ELF-magic base check.
- `pwn_seccomp` decodes seccomp-BPF (seccomp-tools, raw `bpf_hex`, or a binary
  scan), names every allowed syscall, and recommends ORW/SROP/sendfile/
  shellcode.
- `pwn_heap_sim` models tcache, fastbins, unsorted splitting, small-bin exact
  fits, top consolidation, and adjacent user-address deltas.
- `pwn_heap_replay` runs the real challenge with an `LD_PRELOAD`
  malloc/free/calloc/realloc logger (filtered to the target process) and
  returns the actual allocation order, live chunks, and adjacent deltas.
- `pwn_orw_chain` builds a seccomp-safe open/read/write chain with gadget
  fallbacks (`pop rsi; pop r15; ret`, `xchg rdx, rax; ret`, `syscall; ret`) and
  returns per-qword notes, blob hex, and path/buffer layout.
- `pwn_crash_triage` runs an exploit with an `LD_PRELOAD` SIGSEGV/SIGSYS
  handler and diagnoses raw gadget offsets missing the base, null returns,
  seccomp kills, and heap corruption. Both local-run tools default
  `auto_libc=True` and mount the host glibc/loader when the solver image's
  glibc is too old for the binary.
- `record_artifact_recovery` stores a flag read from the target's own file as
  `strong_candidate` with a transcript hash; it never claims platform
  verification.
- `pwn_plan` combines pwn triage, seccomp decoding, and multi-query playbook
  retrieval with a top-of-query guarantee, so the unknown-libc, heap-UAF, and
  ORW techniques surface instead of generic imported write-ups.
- `pwn_py` exposes pwntools (`ELF`, `ROP`, `SigreturnFrame`, `asm`,
  `shellcraft`) plus the recon helpers.
- `docs/PWN_RECON.md` documents the whole loop.
- Tests: `tests/test_pwn_recon.py` covers seccomp allow-list decoding, heap
  layout (KOH KER `U+0x30` victim), ORW gadget fallbacks, SROP frame layout,
  profile cache/guess, and crash-report diagnosis.

## 0.3.1 — 2026-12-04

### Added

- Artifact-first forensic tools: `pcap_triage`, `decode_dns_exfil`,
  `unpack_python_loader`, `recover_prng_seed`, `stego_palette_sampler`,
  `kdf_search`, `record_step`, `attach_evidence`, `forensics_autotriage`, and
  `forensics_help`.
- `manual_steps` persistence and write-up timeline merge, so manual solves no
  longer produce "No steps recorded".
- Structured Evidence Chain in write-ups from `attach_evidence` (file, ZIP
  member, row, offset, SHA-256).
- Executable skills `gap-forensics-dns-label-exfil`,
  `gap-forensics-python-pyc-staged-loader`, `gap-forensics-prng-seed-recovery`,
  and `gap-stego-png-palette-key`.

### Fixed

- `unpack_python_loader` parses untrusted marshal data in a disposable worker;
  malformed or cross-version code objects can no longer segfault the server.
- `kdf_search` supports the nonce between key and counter, which is required by
  common malware XOR streams.
- Flag candidates recorded with `record_finding` also persist a finding, so
  write-ups and evidence scoring see them.
- `pcap_triage` re-lists existing exported objects on repeated calls.

## 0.3.0 — 2026-12-04

### Added

- `reconstruct_timeline` and `attribute_identity`: mixed local-offset
  normalization to UTC, cross-source event merge (JSON chat, HTML render,
  CDN/access logs, EXIF), identity graph (handle ↔ uid ↔ IP ↔ user agent ↔
  file), and ranked leak suspects with exact UTC event time.
- `forge_key_candidates` and `key_search_ledger`: identity+event-time key
  material with exhaustive separators/hashes/encodings, XOR/RC4/AES-CTR/CFB/
  OFB/ChaCha20 testing, and a persisted coverage ledger that reports missing
  separators/hash modes/ciphers.
- `discover_challenge_leads` and automatic source-folder scanning in
  `submit_challenge`: write-up/README/manifest discovery stored as untrusted
  leads. `analyze_challenge` now returns leads, decoys, and a timeline.
- `scan_decoys`: extracts embedded "stop analyzing / the flag is X" claims and
  fake flags. `verify_flag` rejects decoy-only candidates.
- `check_flag_platform`: CTFd probe with placeholder/local-verification guard;
  `verify_flag` and `submit_flag_ctfd` refuse placeholder challenges by default.
- New techniques `forensics.timeline_correlation` and
  `crypto.identity_time_keyforge`, plus a tested playbook
  `gap-timeline-identity-keyforge`.

### Changed

- `verify_flag` now accepts event-specific flag prefixes such as `AICA{...}`
  when the payload is flag-shaped and artifact-backed.
- `analyze_challenge` accepts `paths`, `include_timeline`, and `include_leads`
  and returns `leads`, `decoys`, and `timeline` alongside the strategy.
- `submit_challenge` accepts `scan_leads` and reports discovered leads.
- Forensics hypotheses now include timeline normalization, edit/deletion
  shadows, and actor+UTC-event-time key forging.

### Fixed

- Local placeholder CTFd challenges can no longer be mistaken for event
  verification.
- Decoy flags embedded in analyst notes/HTML comments are kept out of the
  candidate set unless an official platform accepts them.

## 0.2.0 — 2026-12-03

### Added

- Write-up fallback in repository ingestion: thin or non-spoiler Markdown files
  are indexed as writeups when no quality playbook is extracted. The report now
  exposes `writeup_only` and `writeup_chunks`, and the checkpoint records
  `writeup_indexed`.
- MCP tools `ingest_writeup_batch`, `sync_skills`, and `prune_missing`
  (dry-run by default, deletion requires `confirm=true`).
- Skills corpus and executable-skill workflow, including planner selection,
  artifact/target requirements, and skill run telemetry.
- Solver image additions: hashcat with CPU OpenCL, office2john, msoffcrypto,
  h3, argon2-cffi, zsteg, and pinned Ruby gems for one_gadget/seccomp-tools.
- Documentation for the agent loop, failure records, playbook schema v2,
  retrieval semantics, and the local toolkit.

### Changed

- Writeup document IDs now derive from a hash of the full source path instead
  of the basename, preventing collisions between same-named files.
- `writeup_indexed` checkpoints are treated as cached on re-runs.
- Docker solver and browser build scripts resolve the repository root
  correctly.

### Fixed

- Thin writeups are no longer rejected by the GitHub importer.
- `prune_missing` can preview candidates without deleting them.
- Removed a duplicate OpenCL ICD package from the solver Dockerfile.
