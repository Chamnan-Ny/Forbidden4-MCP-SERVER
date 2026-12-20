# Skill Research and Corpus Upgrade (GitHub + Documentation Sources)

**Date:** 2026-12-20
**Goal:** find public Agent Skills (`SKILL.md`) repositories and non-GitHub
official documentation, standards, and security research that cover frontier
CTF and multi-stage gaps, then distill and integrate the useful techniques into
CTF Hunter without executing downloaded code.

## Method

- Searched GitHub/web for Agent Skills repositories covering CTF, reverse
  engineering, binary exploitation, web exploitation, crypto, forensics, OSINT,
  cloud/Kubernetes, Active Directory, AI/LLM security, and multi-stage
  orchestration.
- Cloned selected repositories read-only under `/tmp/opencode/skill-research`
  for inspection (never imported their scripts or ran their code).
- Reviewed licenses and available `SKILL.md` / reference counts.
- Wrote **original, adapted skills** in CTF Hunter's schema under
  `skills/<category>/` with explicit attribution metadata (`source_url`,
  `source_license`) and safe local probes instead of copying third-party scripts.
- Validated every skill through `SkillManager.validate_all` and ran the
  isolated evaluation suite.

## Repositories evaluated

| Repository | License | Skill material inspected | Used for |
|---|---|---|---|
| [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) | MIT | 12 `SKILL.md` + ~190 deep reference notes (pwn heap/FSOP/kernel, crypto lattice/ZKP/PQ, RE MBA/Unicorn, web, forensics, stego) | Pwn, crypto, reverse, forensics, stego, web depth |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | MIT | 89 `SKILL.md` incl. 40 `competition-*` chains, `attack-chain`, `pwn-chain`, `firmware-pentest`, `binary-diff`, `patch-diff-exploit`, `identity-federation`, `cloud-k8s` | Multi-stage orchestration, reverse, firmware, binary diff, AD/identity |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | Apache-2.0 | 818 `SKILL.md` across 34+ domains mapped to MITRE/NIST frameworks | Deep memory/DFIR, cloud/K8s logs, ADCS/AD/Entra/BloodHound, AI/RAG/MCP, firmware/UEFI, OSINT/leak sites |
| [NoorQureshi/security-skills](https://github.com/NoorQureshi/security-skills) | MIT | 206 `SKILL.md` across 23 domains (AI/ML, API, cloud, AD, CTF, reverse, tooling, reporting) | AI/LLM/MCP, API/GraphQL/gRPC, cloud, AD, reverse, CTF workflow |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | MIT | 79 `SKILL.md` offensive curriculum: AD, cloud, container/K8s, CI/CD, JWT/OAuth, API, web, Windows/EDR evasion, fuzzing, wireless/IoT | AD/cloud identity, container escape, EDR/Windows mitigations, fuzzing, web chains, CI/CD, hardware |
| [transilienceai/communitytools](https://github.com/transilienceai/communitytools) | MIT | 50 `SKILL.md` + references/tools: attack-path stitcher, authenticated-session acquisition, coordination/validator roles, cloud defense, blockchain security, cryptography | Multi-stage state/proof gates, attack tree, session pivots, cloud/blockchain |
| [DsokeyyV/web-vuln-skills](https://github.com/DsokeyyV/web-vuln-skills) | MIT | 1 router `SKILL.md` + 61 docs: 21 vuln classes, 9 exploit chains, WAF/CSP/auth bypass docs, payload references | Web exploit chains, smuggling/race, SSRF cloud, SQLi/LFI/upload/deser, client-side/auth |
| [OSINT-Forge-Community/osint-forge-skills](https://github.com/OSINT-Forge-Community/osint-forge-skills) | Apache-2.0 | 16 `SKILL.md` + ~170 references: case start/export, provenance, hypothesis audit, domain infra, geolocation, media, Windows/log timelines | OSINT provenance, hypothesis audit, infrastructure, media geolocation, timeline |
| [BountyForge-xyz/pwn-skill](https://github.com/BountyForge-xyz/pwn-skill) | MIT | 1 deep `SKILL.md` (primitive-driven pwn: triage -> leak -> write -> exec, heap, format, sandbox, kernel) | Primitive-driven exploit chain, heap/kernel/sandbox skills |
| [naravid19/claude-ctf-skills](https://github.com/naravid19/claude-ctf-skills) | MIT | CTF plugin packaging of `ljagiello/ctf-skills` + 9 subagents, exploit scripts, async fuzzer, crypto helpers | Verification of CTF skill packaging patterns and script workflow ideas |
| [mrsreeindian/ctf-solver-skill](https://github.com/mrsreeindian/ctf-solver-skill) | MIT | 7 category references + helper scripts + writeup template | Category routing/triage cross-check |
| [trailofbits/skills](https://github.com/trailofbits/skills) | CC-BY-SA-4.0 | 100 `SKILL.md` security audit/review workflows | Reference only; share-alike content was not copied |
| [anthropics/skills](https://github.com/anthropics/skills) | See repo | 20 `SKILL.md` including Agent Skills template/spec/skill-creator | Reference for Agent Skills progressive-disclosure patterns |

### Additional leads checked

- [Hyunsoo-ds/kpwn-kit](https://github.com/Hyunsoo-ds/kpwn-kit): kernel/QEMU
  environment loop with `kernel-env` and `qemu-escape-env`; no LICENSE file
  found, so **no content or code was copied**; recorded as an external tooling
  lead only.
- [securityfortech/hacking-skills](https://github.com/securityfortech/hacking-skills)
  (43 `SKILL.md`, no LICENSE file found), `HackC0der/pwntools-skills` (no
  license found), and `Eyadkelleh/awesome-skills-security` (payload/wordlist
  pack, no license found): inspected as leads; not copied.
- [ghostsecurity/skills](https://github.com/ghostsecurity/skills) (Apache-2.0)
  and [x-glacier/kali-pentest](https://github.com/x-glacier/kali-pentest)
  (Apache-2.0): appsec/tool-reference leads evaluated for future work.
- `securityfortech/awesome-security-skills` and
  `pranshxc/awesome-claude-skills-security`: discovery lists used to locate the
  licensed source repositories above.

## New researched skills (56)

All files live in `skills/<category>/` and carry `source_url`,
`source_license`, full structured metadata, `auto: true`, `trusted: true`,
validation dependencies, and safe local probe blocks.

### Multi-stage / cross-cutting orchestration (3, `misc`)

- `misc-multistage-state-bus` — typed state ledger + proof gates
- `misc-multistage-attack-tree` — bounded hypothesis tree, wildcard branch, pivot rules
- `misc-multistage-pivot-sessions` — session artifacts, auth/OTP acquisition, post-auth/lateral pivots

### Pwn (6)

- `pwn-primitive-driven-exploit-chain`
- `pwn-glibc-heap-fsop-modern`
- `pwn-kernel-qemu-escape-chain`
- `pwn-browser-v8-wasm-sandbox-escape`
- `pwn-windows-mitigation-edr-evasion`
- `pwn-fuzz-crash-to-primitive`

### Crypto (6)

- `crypto-lattice-cvp-hnp-lwe`
- `crypto-zkp-r1cs-proof-audit`
- `crypto-ecc-pairing-postquantum`
- `crypto-aead-nonce-tag-forgery`
- `crypto-coppersmith-oracle-chain`
- `crypto-garbled-circuits-secret-sharing`

### Reverse (7)

- `reverse-vm-lifting-trace-inversion`
- `reverse-mba-opaque-predicates-deobfuscation`
- `reverse-commercial-protectors-anti-analysis`
- `reverse-unicorn-emulation-harness`
- `reverse-firmware-iot-uefi-chain`
- `reverse-binary-diff-patch-to-exploit`
- `reverse-managed-mobile-jit-deobfuscation`

### Web (8)

- `web-auth-chain-jwt-oauth-saml`
- `web-request-smuggling-desync`
- `web-race-condition-single-packet`
- `web-ssrf-cloud-metadata-chain`
- `web-sqli-lfi-upload-deser-rce`
- `web-api-graphql-grpc-bola-logic`
- `web-client-side-csp-xsleak-browser-chain`
- `web-cicd-actions-supply-chain`

### Forensics (6)

- `forensics-raid-lvm-encrypted-volumes`
- `forensics-deep-memory-rootkit-credentials`
- `forensics-advanced-pcap-custom-protocol`
- `forensics-cloud-k8s-saas-timeline`
- `forensics-mobile-chat-keychain-recovery`
- `forensics-anti-forensics-timestomp-dfir`

### Stego (5)

- `stego-jpeg-dct-adaptive-steganalysis`
- `stego-audio-video-advanced-modems`
- `stego-polyglot-container-repair`
- `stego-network-covert-channels-advanced`
- `stego-text-unicode-ai-watermarks`

### OSINT (5)

- `osint-case-provenance-hypothesis-audit`
- `osint-identity-resolution-graph`
- `osint-infrastructure-fingerprint-correlation`
- `osint-media-video-3d-geolocation`
- `osint-breaches-darkweb-corporate`

### Misc (6 additional; 9 total with multi-stage)

- `misc-long-horizon-pybash-jail-oracle`
- `misc-hardware-rf-sdr-ics-pipeline`
- `misc-ai-llm-mcp-redteam`
- `misc-blockchain-evm-solana-exploit`
- `misc-cloud-container-escape-pivot`
- `misc-constraint-solvers-games-esolangs`

### Active Directory (4)

- `ad-hybrid-entra-cloud-identity-chain`
- `ad-modern-adcs-esc-certificate-abuse`
- `ad-attack-path-bloodhound-opsec`
- `ad-kerberos-delegation-federation-token`

## Second research pass — 40 additional skills

Additional MIT/Apache-2.0 repositories inspected in pass 2:

| Repository | License | Material used |
|---|---|---|
| `trilwu/secskills` | MIT | Engagement-state ledger, vulnerability-research orchestration, binary/source audit, malware/C2 analysis, Windows/Linux endpoint DFIR, shellcode/memory/cloud IR, hardened container escape, CI/CD OIDC, serverless, Go/Rust/macOS/iOS reversing, detection engineering |
| `Cristallin2006/DSH-CTF-Mode` | MIT | Analysis memory/session/orchestration, CTF attack-chain, binary vulnerability audit, unpack/memory-dump integrity |
| `evertrustai/claude-hunter` | MIT | Model extraction/inversion, adversarial ML, agentic/excessive-agency, MCP tool abuse, RAG/context/memory poisoning, multimodal injection, LLM auth/CSRF |
| `gl0bal01/malware-analysis-claude-skills` | MIT | Malware triage, specialized file analysis, dynamic sandbox behavior, config/IOC extraction, detection reports |
| `elementalsouls/Claude-OSINT` | MIT | External attack surface from legal identity, cloud/SaaS exposure, identity-provider/federation recon, exposure risk quantification |
| `D4rkDr4gon/security-agent-skills` | Apache-2.0 | Phishing/email triage, secrets/supply-chain audit, defensive DFIR workflows |
| `awarexone/web3-bug-bounty-hunting-ai-skills` | MIT | DeFi bug classes, Foundry PoC/fork reconstruction, Web3 audit workflow |
| `DarkNavySecurity/web3-skills` | MIT | Blockchain node/client audit across P2P, consensus, RPC, mempool, native memory safety |
| `omermaksutii/RugProof` | MIT | Rule-based DeFi invariants: Uniswap V4 hooks, Solady/permit, ERC4626/4337, proxy/diamond, cross-chain |
| `openrec0n/cloak` | Apache-2.0 | AWS IAM/STS/service enumeration and role-assumption workflows |
| `NULL200OK/null200ok-bug-bounty-skill` | MIT | Bug-bounty scope/recon/triage/dedupe/reporting workflow |
| `Garyson26/Trident-SecOps-Skills`, `Masriyan/Claude-Code-CyberSecurity-Skill`, `mukul975/Threatswarm`, `Superchileno/cybersecurity-skills`, `Mikaru0Mystic/sectinel`, `wellingtonlee/malware-analysis-skills`, `affaan-m/ECC` | various | Inspected as supporting leads; no unlicensed bulk content copied |

### Additional 40 skills by category

- **Multi-stage/state/analysis (misc, 2):** `misc-engagement-state-ledger`,
  `misc-vulnerability-research-orchestration`
- **Reverse (4):** `reverse-vulnerability-audit-input-screening`,
  `reverse-re-unpack-memory-dump-integrity`,
  `reverse-code-audit-taint-false-positive`,
  `reverse-go-rust-macos-ios-binaries` (4)
- **Forensics (11):** `forensics-malware-triage-config-extraction`,
  `forensics-malware-dynamic-sandbox-evasion`,
  `forensics-c2-protocol-detection-engineering`,
  `forensics-phishing-email-header-attachment`,
  `forensics-windows-endpoint-timeline-deep`,
  `forensics-linux-persistence-logs-hunt`,
  `forensics-shellcode-staged-loader-triage`,
  `forensics-cloud-incident-response`,
  `forensics-detection-rule-authoring`,
  `forensics-secrets-supply-chain-audit`,
  `forensics-web-backdoor-hunt`
- **OSINT (3):** `osint-external-attack-surface-mapping`,
  `osint-cloud-saas-identity-provider-recon`,
  `osint-exposure-risk-quantification`
- **Misc (12):** `misc-ai-model-extraction-inversion`,
  `misc-ai-agentic-mcp-excessive-agency`,
  `misc-ai-rag-multimodal-memory-poisoning`,
  `misc-web3-defi-bug-classes-audit`, `misc-web3-foundry-fork-poc`,
  `misc-web3-client-node-auditor`, `misc-web3-defi-invariant-rule-audit`,
  `misc-cloud-aws-iam-sts-enumeration`,
  `misc-eks-gke-aks-managed-k8s-attack`,
  `misc-serverless-ci-oidc-trust-abuse`,
  `misc-hardened-container-escape-deep`,
  `misc-auditing-mcp-tool-security` (12)
- **Active Directory (3):** `ad-mssql-exchange-lateral-chains`,
  `ad-sccm-gpo-adidns-trust-abuse`, `ad-adfs-golden-saml-federation-abuse`
- **Pwn (3):** `pwn-format-string-arbitrary-write`,
  `pwn-seccomp-orw-srop-shellchain`, `pwn-userland-kernel-race-toctou`
- **Web (2):** `web-bug-bounty-workflow-dedupe-report`,
  `web-business-logic-state-machine-mapping`

## Typed cross-stage state store (implemented)

The remaining engine gap from pass 1 is now implemented:

- SQLite `stage_state` table (schema v3, `SCHEMA_VERSION=3`) keyed by
  `(challenge_id, kind, key)` with `value`, `source`, `stage`, `status`,
  `confidence`, `proof`, `metadata_json`, timestamps, and run id.
- Kinds: `scope`, `credential`, `key`, `token`, `cookie`, `artifact`, `path`,
  `session`, `capability`, `finding`, `hypothesis`, `proof`, `note`, `other`.
  Statuses: `unverified`, `supported`, `verified`, `refuted`, `superseded`.
- MCP tools `record_stage_state` (insert/update; omitting `value` preserves the
  existing value; `status=verified` requires proof) and `list_stage_state`
  (kind/stage/status filters + summary counts).
- Wired into adaptive planning evidence terms, `investigation_resume_state`,
  and redacted `investigation_export` payloads (values omitted from exports/
  resume; only lengths/hashes/proof metadata).
- Tests: `tests/test_stage_state.py` (value preservation, proof gating,
  validation, filters, cross-challenge isolation, evidence terms, resume/export
  redaction).

## Third research pass — 40 non-GitHub documentation/standards skills

To broaden beyond skill-repository imports, pass 3 researched official
documentation, standards, vendor advisories, academic papers, and security
research sites. Every new item is an original workflow synthesis with
`source_type: documentation`, `source_license: Reference-documentation`, and a
primary reference URL (secondary URLs are in each skill body); no third-party
code or extended text was copied.

### Non-GitHub sources used

| Source | Type | Skills derived |
|---|---|---|
| PortSwigger Web Security Academy | Web security research/docs | WebSocket CSWSH/handshake/message injection, cache poisoning/deception, clickjacking, password-reset/MFA logic, web LLM prompt injection/excessive agency (5) |
| OWASP GenAI Security Project (`genai.owasp.org`) | OWASP Top 10 LLM 2025 | LLM01-LLM10 audit matrix (1) |
| IACR ePrint 2015/753, Black Hat EU 2015, Quarkslab DFA | Academic/applied crypto research | White-box DCA, DFA, and table extraction (1) |
| ChipWhisperer docs/SCA101 | Hardware side-channel docs | CPA/DPA power-trace attack workflow (1) |
| RFC 8998 / RFC 7836 / RFC 3713 | IETF standards | SM4, GOST, Camellia, ARIA, SEED, XTEA, SPECK, PRESENT analysis (1) |
| Berlekamp-Massey references, NIST SP 800-22 | Algorithm/standards reference | LFSR recovery/correlation and BM probe (1) |
| CVE.org, CISA Dirty Pipe alert, Black Hat USA 2022 DirtyCred | CVE/advisory/paper | DirtyPipe page-cache overwrite and DirtyCred credential swapping (1) |
| Linux kernel docs (`docs.kernel.org`) | Kernel docs | userfaultfd/FUSE race widening; eBPF verifier exploitation (2) |
| Microsoft Learn Windows drivers/security + MSRC | Vendor docs | Windows kernel driver/HEVD-style exploitation (1) |
| NIST IR 8428, CISA ICSNPP, Zeek ICS parsers | Standards/ICS docs | OT/ICS protocol pcap forensics (1) |
| OpenZFS docs/zdb, Btrfs, XFS, F2FS docs | Filesystem docs | ZFS/Btrfs/XFS/F2FS read-only recovery (1) |
| RFC 9000/9001, Wireshark TLS/QUIC docs | IETF/tool docs | QUIC/HTTP-3 PCAP decryption (1) |
| LOLBAS project, MITRE ATT&CK | Detection/technique catalogs | Windows LOLBAS/LOTL command-line detection (1) |
| Linux ISO-TP/CAN docs, udsoncan/can-isotp docs | Kernel/protocol docs | Automotive CAN/ISO-TP/UDS forensics (1) |
| OpenSky API, FAA ADS-B, IMO AIS | Aviation/maritime docs | Flight ADS-B and maritime AIS tracking (1) |
| NOAA solar calculations, Copernicus Sentinel docs | Scientific/imagery docs | Satellite imagery and shadow chronolocation (1) |
| RIPEstat Data API, RIPE RIS, CAIDA BGPStream | Routing research docs | BGP/ASN/passive-DNS history pivots (1) |
| Project IceStorm, Project Trellis, Yosys docs | Open FPGA docs | FPGA bitstream/gateware reversing (1) |
| Python `marshal`/`dis`/importlib docs | Language docs | Python bytecode/.pyc/PyInstaller reversing (1) |
| NXP AN10833/AN10969, ePrint 2024/1275 | NFC chip/research docs | RFID/NFC MIFARE Classic/Ultralight/DESFire analysis (1) |
| GPS.gov, u-blox receiver documentation | GNSS docs | NMEA/UBX/RTCM/RINEX and spoofing analysis (1) |
| Microsoft Defender for Identity ESC15, MSRC CVE-2024-49019, TrustedSec EKUwu | Vendor/vulnerability research | ADCS ESC15 application-policy abuse (1) |
| Microsoft Open Specifications + Windows authentication docs | Protocol docs | Coercion/NTLM relay matrix (1) |
| Microsoft DPAPI/LSA/Credential Guard docs | Vendor docs | DPAPI, LSA secrets, Credential Manager/Vault forensics (1) |
| Wikipedia Paillier/ElGamal references | Math/crypto references | Homomorphic/malleable public-key cryptanalysis (1) |
| Frida docs (`frida.re`) | Dynamic instrumentation docs | Android Frida runtime hooking/dumping workflow (1) |
| Apple Developer docs, LLVM Mach-O docs, Frida iOS docs | Vendor/language docs | iOS Mach-O/Objective-C/Swift reversing (1) |
| Google Cloud IAM and metadata docs | Cloud vendor docs | GCP IAM/metadata/Workload Identity attacks (1) |
| Microsoft Entra PRT and Graph auth docs | Identity vendor docs | Entra PRT, token acquisition, Graph API abuse (1) |
| Docker image/overlayfs docs, OCI Image Spec | Container docs/spec | Docker/OCI layer and overlay2 forensics (1) |
| Wireshark Wi-Fi wiki, Wi-Fi Alliance security docs | Protocol/tool docs | Wi-Fi 802.11 PCAP, WPA handshake/PMKID analysis (1) |
| Bluetooth SIG Core specs, Wireshark Bluetooth wiki | Protocol specs/docs | BLE HCI/GATT/ATT capture analysis (1) |
| Linux kernel audit/eBPF trace docs and auditd man pages | Kernel docs | auditd and eBPF/bpftrace trace forensics (1) |
| ETSI standards, LoRa Alliance LoRaWAN spec | Standards docs | SDR decoding for DVB, P25/TETRA, LoRa, ACARS (1) |
| Python pickle/pickletools/PyYAML docs | Language/library docs | Python pickle/PyYAML/joblib deserialization exploitation (1) |

### Added 40 skills by category

- **Web (6):** `web-websocket-cswsh-injection`,
  `web-cache-poisoning-deception`, `web-clickjacking-ui-redress`,
  `web-password-reset-mfa-bypass`, `web-llm-prompt-injection-agency`,
  `web-python-pickle-pyyaml-deserialization`
- **Crypto (5):** `crypto-lfsr-berlekamp-massey`,
  `crypto-side-channel-power-analysis`, `crypto-whitebox-dca-dfa`,
  `crypto-nonstandard-block-ciphers`, `crypto-homomorphic-paillier-elgamal`
- **Pwn (4):** `pwn-kernel-dirtypipe-dirtycred`,
  `pwn-kernel-userfaultfd-fuse-race`, `pwn-ebpf-verifier-exploitation`,
  `pwn-windows-kernel-driver-hevd`
- **Forensics (8):** `forensics-ot-ics-protocol-pcap`,
  `forensics-zfs-btrfs-xfs-f2fs-recovery`, `forensics-quic-http3-decrypt`,
  `forensics-lolbas-lotl-detection`, `forensics-automotive-can-uds`,
  `forensics-docker-oci-image-layer-analysis`,
  `forensics-wifi-80211-pcap-pmkid`,
  `forensics-linux-auditd-ebpf-trace-analysis`
- **OSINT (3):** `osint-flight-maritime-tracking`,
  `osint-satellite-chronolocation-shadow`, `osint-bgp-asn-dns-history`
- **Reverse (4):** `reverse-fpga-bitstream-icestorm-trellis`,
  `reverse-python-bytecode-marshal`,
  `reverse-android-frida-dynamic-instrumentation`,
  `reverse-ios-macho-objc-swift-analysis`
- **Misc (6):** `misc-owasp-llm-top10-audit`, `misc-rfid-nfc-mifare-proxmark`,
  `misc-gnss-gps-ubx-nmea-forensics`,
  `misc-gcp-iam-metadata-workload-identity`,
  `misc-bluetooth-ble-gatt-pcap-analysis`,
  `misc-sdr-dvb-p25-lora-telemetry`
- **Active Directory (4):** `ad-adcs-esc15-application-policy`,
  `ad-coercion-relay-matrix`, `ad-dpapi-lsa-credential-extraction`,
  `ad-entra-id-prt-graph-token-abuse`

All 40 were validated (`tests/test_researched_skills.py` checks attribution,
source type/license, unique IDs, required IDs, dependency closure, and
metadata) and executed through `SkillStore.sync()` into the live
`~/.local/share/ctf-hunter-mcp/knowledge.db` (3,264 skill docs, 40 with
`source_type=documentation`).

## Fourth research pass — 25 additional non-GitHub documentation skills

Pass 4 closes the remaining domain gaps identified after the third pass. All
items are original workflows with `source_type: documentation` and
`source_license: Reference-documentation`; sources are official standards,
vendor docs, and protocol/security documentation.

### Additional sources and skills

| Source area | Skills added |
|---|---|
| SIP/RTP/RTCP/STUN/TURN RFCs (3261/3550/3711/5766/8445/8656/8829) | `forensics-voip-sip-rtp-pcap`, `web-webrtc-stun-turn-ssrf` |
| ROS/ROS2 + AUTOSAR + MAVLink + CSA-IoT/Thread Group docs | `misc-ros2-dds-robotics`, `misc-mavlink-drone-telemetry`, `misc-automotive-doip-someip-lin-flexray`, `misc-zigbee-thread-matter-zwave` |
| TCG TPM 2.0, Android Verified Boot/Trusty, Microsoft Secure Boot, OP-TEE | `misc-tpm2-measured-boot-attestation`, `misc-secure-boot-trustzone-tee-android-avb` |
| Apple XNU/Platform Security, Android GKI/SELinux, Chromium security/V8/Mojo | `pwn-macos-xnu-kernel-exploitation`, `pwn-ios-kernel-trustzone-exploitation`, `pwn-android-kernel-avb-trustzone`, `pwn-browser-sandbox-ipc-mojo-jit` |
| LLVM/IBM PowerPC, Espressif ESP-IDF, Microchip AVR docs | `reverse-powerpc-sparc-binaries`, `reverse-avr-xtensa-esp32-firmware` |
| RFC 4121/4303, MS-SMB2, DICOM, HL7/FHIR, RFC 8010/8011 | `forensics-smb3-kerberos-ipsec-decryption`, `forensics-dicom-hl7-fhir`, `forensics-printer-nvram-embedded-flash` |
| W3C WebAuthn-3, FIDO CTAP2, Apollo Federation, gRPC reflection | `web-webauthn-fido2-passkeys`, `web-graphql-federation-grpc-reflection` |
| RFC 8391/8554, FIPS 203/204/205, Circom/Noir, RFC 9591 | `crypto-hash-based-signatures-xmss-lms`, `crypto-zkvm-threshold-mpc-audit`, `crypto-pq-implementation-side-channel` |
| OCI/Oracle Cloud, Alibaba Cloud, Cloudflare Workers, Firebase, Supabase, MQTT/CoAP/AMQP | `misc-cloud-oci-alibaba-iam-metadata`, `misc-cloud-cloudflare-firebase-supabase`, `misc-iot-mqtt-coap-amqp` |

### Fourth-pass additions by category

- **Web (3):** `web-webauthn-fido2-passkeys`,
  `web-graphql-federation-grpc-reflection`, `web-webrtc-stun-turn-ssrf`
- **Crypto (3):** `crypto-hash-based-signatures-xmss-lms`,
  `crypto-zkvm-threshold-mpc-audit`, `crypto-pq-implementation-side-channel`
- **Pwn (4):** `pwn-macos-xnu-kernel-exploitation`,
  `pwn-ios-kernel-trustzone-exploitation`, `pwn-android-kernel-avb-trustzone`,
  `pwn-browser-sandbox-ipc-mojo-jit`
- **Forensics (4):** `forensics-voip-sip-rtp-pcap`,
  `forensics-smb3-kerberos-ipsec-decryption`, `forensics-dicom-hl7-fhir`,
  `forensics-printer-nvram-embedded-flash`
- **Reverse (2):** `reverse-powerpc-sparc-binaries`,
  `reverse-avr-xtensa-esp32-firmware`
- **Misc (9):** `misc-ros2-dds-robotics`, `misc-mavlink-drone-telemetry`,
  `misc-automotive-doip-someip-lin-flexray`, `misc-zigbee-thread-matter-zwave`,
  `misc-tpm2-measured-boot-attestation`,
  `misc-secure-boot-trustzone-tee-android-avb`, `misc-iot-mqtt-coap-amqp`,
  `misc-cloud-oci-alibaba-iam-metadata`,
  `misc-cloud-cloudflare-firebase-supabase`

### Corpus, engine, evaluation, and tooling gap closure

- All 173 researched skills plus 277 legacy active skills carry a second
  keyword-matched curated dependency (category guide + relevant technique
  anchor): 450 of 451 active skills have two dependencies (the remaining one
  is the intentional active-directory anchor); dependencies validate with 0
  missing edges (3,740 unique edges total). Four duplicate generated challenge
  files were removed so every indexed skill ID maps to exactly one file.
- `attack_tree.py` + `attack_tree_plan` MCP tool implement bounded attack-tree
  planning over parent/child hypotheses and typed stage-state proofs (refuted
  subtree blocking, frontier ranking, proof gates, synthetic seed fallback);
  adaptive waves consume evidence-backed branch terms and can execute multiple
  independent frontier branches concurrently (`parallel_branch_techniques` +
  bounded `max_parallel` workers).
- `verify()` includes a deterministic independent reviewer (`review_candidate`)
  that re-hashes attachment refs, verifies byte offsets, detects description/
  hint-only leaks, and reports `independent_review` verdict/followup checks;
  orchestrator records followup review events. An optional model-assisted
  second opinion (`model_review_candidate` / `CTF_HUNTER_MODEL_REVIEW_ENABLED`,
  default off) is wired to `call_with_fallback` and remains advisory.
- Placeholder/redacted flag-shaped samples (for example
  `HackCTF{...redacted...}`) are detected by `verify()` and kept as
  low-confidence candidates instead of triggering early strong-candidate stops.
- New generic techniques from real-artifact misses:
  `crypto.lcg_truncated` (LLL+CVP lattice recovery for high-bit-truncated LCG
  readings plus SHA-256 state-byte keystream decryption) and
  `reverse.stack_vm` (ELF `.rodata` stack-machine bytecode discovery, Z3
  symbolic constraint solving, and flag extraction). Classifier fixes add
  plural keyword matching, filename `pwn` hints, and forensic/reverse keyword
  weights.
- Solver images were split into a compact base and optional profiles: base
  `latest` **3.65 GB** (image `dfe4e87edadb`) contains tesseract eng+khm,
  trimmed/stripped rizin/radare2, 7z, stegseek, cryptsetup/dislocker/libbde/
  libfvde/libluksde, whois/dig, adb, jumbo John + 2john helpers, impacket,
  certipy-ad, google-auth, pytesseract, py7zr, oletools/pylnk3,
  pypdf/openpyxl/python-docx/pikepdf, mutagen/soundfile, wasmtime, and wabt;
  optional profiles `blockchain` (4.06 GB), `mobile` (4.49 GB), `audio`
  (3.98 GB; Whisper weights mounted from host cache), `forensics` (4.05 GB),
  `sage` (6.74 GB), plus a `full` union target. `run_solver(profile="auto")`
  picks from code signals. All built profiles were command/import-verified and
  strict-sandbox corpus replay passed at 13/16 (mean 15.21 s).
- Evaluation dataset expanded to **33 cases** (`frontier` tier: 18 cases
  including two multi-hop chain fixtures); `--allow-network` opt-in added to
  evaluation and corpus replay; final frontier tier measured **18/18 recovery,
  54 executed, 0 unnecessary, mean 11.67 s** and full suite **33/33 recovery,
  104 executed, 0 unnecessary, mean 13.94 s**.
- Retrieval benchmark expanded to 15 topics and saved to
  `benchmarks/results/retrieval-quality.json` (60→30 docs after prune,
  recall@5/MRR/top-1 all 1.0, duplicate slot rate 0.0); a corpus-wide skill
  retrieval benchmark (`scripts/benchmark_skill_retrieval.py`) saved
  `benchmarks/results/skill-retrieval-quality.json` (54 queries): title
  top-1/top-5/MRR 1.000; trigger top-1 0.9815, top-5 1.000, MRR 0.9907.
- Tool profiles: `deferred` exposes 102 core + validated gateway (103 visible,
  216 hidden/searchable); new `lite` profile exposes 45 workflow essentials +
  gateway (46 visible) for context-limited clients. `SkillStore.sync()` now
  fingerprints every skill file path/size/mtime so editing an older file with
  a newer/future-dated sibling still reindexes.
- Real-corpus replay improved from **7/16 (43.75%)** to **13/16 strong
  (81.25%)** and **13/16 exact (81.25%)**, classification **16/16 (100%)**,
  mean 12.71 s (strict-sandbox mean 15.21 s): additions include split-flag
  comment/base64 assembly (View Source), SHA-512 wordlist cracking with
  template substitution (CADT), filename-derived steghide extraction (Stark's
  Hidden Protocol), layered crypto-chain inversion (Eigenstate Collapse),
  archive/EXIF/OCR artifact-clue assembly (Ghost Route), and OOXML/email/LNK
  KDF decryption with a truncated-DKIM-prefix sweep and context-ranked
  settlement record (hidden-escrow). Remaining misses are three live/network
  targets (Handler, Tonle Reversal, No FA; Tonle and No FA timed out on
  re-probe).
- Hardened `verify`/fragment handling: comment/HTML delimiters no longer get
  folded into fragment heads, and suffix slices from JSON/CSS attributes are
  rejected as split-flag tails; fixed analyzer-sandbox single-pass path
  rewriting for files directly under `/tmp`, and added decoded EXIF
  `UserComment` extraction. Upgraded `web.recon` to crawl same-origin links,
  forms, JS files, JS-discovered endpoints, and `Location` redirects (bounded
  30 requests), scan response headers for flags, and accept self-signed HTTPS
  lab certificates; validated with end-to-end local HTTP/HTTPS challenges
  (`tests/test_real_competition_flows.py`).
- 12 new official-documentation web-exploitation skills added (77 documentation
  syntheses total / 173 researched skills); migration/test suite expanded with
  actual-artifact and synthetic chain tests.

## Code and metadata changes

- `Skill` exposes `source_url` and `source_license`; `parse_skill`,
  `Skill.from_document`, `SkillStore.sync`, and `SkillManager._summary` preserve
  attribution in indexed metadata.
- Every researched skill has explicit `version`, `level`, `depends_on`
  (category guide), `references`, `created_at`, `updated_at`, and
  `evaluation_status`.
- Tests: `tests/test_researched_skills.py` checks attribution/license values,
  category coverage, 96 GitHub + 77 documentation skills, required gap IDs,
  dependency closure, and metadata completeness; `tests/test_stage_state.py`
  verifies state store and `tests/test_attack_tree.py` verifies the attack-tree
  planner, proof gates, and independent verification reviewer. New gap-closure
  coverage lives in `tests/test_gap_closure2.py` and
  `tests/test_gap_techniques.py` (synthetic/actual layered crypto, split flags,
  hash cracking, EXIF comments, OSINT clue assembly, OOXML KDF, steghide, and
  analyzer `/tmp` path rewriting).
- No third-party executables or scripts were copied or run. Every skill uses a
  self-contained safe Python probe or reproducible operator workflow.
- Docs: `docs/TOOLS.md` (319 tools), `docs/SKILL_MANAGER.md`,
  `docs/ARCHITECTURE.md`, `docs/AGENT_CAPABILITIES.md`,
  `docs/AUDIT_AGENT_SYSTEM_0.7.md`, `docs/TOOL_CATALOG.generated.md`, `AGENTS.md`,
  `README.md`, `CHANGELOG.md`.

## Validation and evaluation

- Indexed skill corpus: **3,301 skills** across categories:
  active-directory 38, crypto 316, forensics 210, labs 2, misc 587, osint 63,
  pwn 526, reverse 141, stego 74, web 1,344.
- Active (`auto` + `trusted`): **451** (was 277 before research imports).
- Levels: **2,826 technique**, **466 advanced**, 9 category.
- Dependency edges: 3,740 (0 missing dependencies); 450/451 active skills now
  carry a second keyword-matched dependency (173 researched + 277 legacy active
  skills; one intentional AD anchor has one).
- Validation: **0 invalid, 0 warnings** across all 3,301 indexed skills; 750
  informational `optional_tool_unavailable` entries; 100% metadata coverage for
  all 7 tracked fields; **173 attributed researched skills** (96 GitHub
  MIT/Apache-2.0 + 77 non-GitHub documentation syntheses).
- Live database: `SkillStore.sync(force=True)` ingested **3,301** skill
  documents into `knowledge.db`; all 77 documentation skills are queryable
  (`source_type=documentation`, `source_license=Reference-documentation`).
- Tests: **466/466 passing** (placeholder verification, truncated-LCG and
  stack-VM techniques, layered crypto/OSINT/split-flag/hash/steghide/office KDF
  solvers, analyzer `/tmp` rewrite, solver profile mapping/auto-detection and
  whisper cache mounting, real-network HTTP/HTTPS crawl/redirect/header solves,
  env-profile discovery + reviewer fallback, lite profile, model review
  mock/error paths, skill-sync fingerprint, parallel branch selection, and
  multi-hop evaluation tests).
- Isolated full evaluation (33 cases = 15 core + 18 frontier): **33/33
  recovery, 1.0 strong/category/skill/technique/stage/evidence metrics, 104
  executed techniques, 0 unnecessary (0.0%)**, mean case duration **13.94 s**,
  verified rate 0.0 offline as expected. Frontier tier alone: **18/18, 54
  executed, 0 unnecessary, mean 11.67 s**.
- Automated real-corpus replay after third gap closure: **13/16 strong
  (81.25%), 13/16 exact (81.25%), 16/16 classification (100%)**, mean 12.71 s
  (`benchmarks/results/corpus-evaluation-automated-16.json`; strict-sandbox
  replay 13/16, mean 15.21 s, `corpus-evaluation-automated-16-strict.json`).
- Skill retrieval benchmark: 54 sampled active skills across categories;
  title-query top-1/top-5/MRR 1.000; trigger-query top-1 0.9815, top-5 1.000,
  MRR 0.9907.
- Source metadata verified in SQLite for imported/documentation skills; typed
  state summary verified in resume/export tests.

## Remaining opportunities

- Further fixed-sandbox/corpus rounds and more network-enabled multi-hop bundles
  remain useful (the 18 frontier fixtures include two chained multi-hop chains
  but most are still one-shot artifact fixtures; three corpus misses require
  live/network targets).
- Further cross-domain dependency chains beyond the two-dependency baseline
  (450/451 active skills now have two curated dependencies; graph depth remains
  bounded) and richer semantic retrieval tests.
- Live provider benchmarking still requires a valid model-provider credential;
  the configured gateway key returns HTTP 401 expired.
