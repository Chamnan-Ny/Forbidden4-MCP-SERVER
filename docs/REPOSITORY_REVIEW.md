# Additional repository review

Reviewed 2026-11-25. Decision rule: integrate only capabilities that are not
already covered by the existing 13 specialists and the ctf-hunter solver, and
prefer stdio servers with small dependency footprints.

| Repository | License | Transport | Tools | Decision | Why |
|---|---|---|---:|---|---|
| `pwno-io/pwno-mcp` | CC BY-NC-ND 4.0 | HTTP (`/mcp`), stdio | stateful GDB/pwndbg + pwncli | **not integrated** | Restrictive no-derivatives/non-commercial license; Docker needs `SYS_PTRACE`, `SYS_ADMIN`, unconfined seccomp/AppArmor; overlaps the existing `run_solver` pwntools/GDB workflow. |
| `wgthomas/wireshark-mcp` | MIT | stdio | 20 | **integrated, 10 unique tools** | Unique live capture, interface/device inventory, traffic profiling, security audit, and capture comparison. Basic protocol/DNS/HTTP stats are already covered by the PCAP specialist, so those were filtered out. |
| `ThreatFlux/file-scanner` | MIT | stdio, Streamable HTTP | 17 | **integrated, 13 unique tools** | Unique YARA scanning, document/script/package triage, archive inspection, and deeper PE/ELF/Mach-O reports. Raw disassembly/hex/string tools overlap ReverseLab, so those were filtered out. Prebuilt Rust binary avoids a large Cargo build. |
| `LaureanoOlocco/bear` | MIT | stdio MCP + FastAPI backend | 25+ | **not integrated** | GDB, pwntools, ROPgadget, Ropper, one-gadget, and Ghidra already exist in `run_solver`/ReverseLab. Adding a second backend + MCP process would duplicate the pwn workflow and cost RAM on the 8 GB VM. |
| `AynOps/AynOps` | MIT | stdio | 17 | **integrated, 13 unique tools** | Unique subdomain-takeover, cloud bucket exposure, email SPF/DKIM/DMARC, header, redirect, CVE, and HIBP checks. WHOIS/DNS/port/TLS basics overlap OpenOSINT/osint-mcp, so those were filtered out. |

## Integrated tool filters

- Wireshark: capture, permissions, interfaces, OUI, version, recon, device
  inventory, traffic profile, security audit, capture comparison.
- File Scanner: `analyze_file`, `query_analysis`, documents/scripts/archives,
  Java/npm/Python packages, YARA, file comparison, cache.
- AynOps: tech stack, ASN, full recon, CVE, IP reputation, certificate
  transparency, headers, email security, redirects, cloud exposure,
  robots.txt, subdomain takeover, HIBP.

## Result

```text
Specialists: 16
Registered specialist tools: 1,324
New integrated tools: 36
```

The three new servers use lazy startup and can be stopped with
`stop_specialist(server=...)`; they restart on the next tool call.
