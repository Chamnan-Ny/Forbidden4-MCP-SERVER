# Protocol Seven

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56CE11D1309E61B8`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Protocol_Seven/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Protocol_Seven/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** hard

## Description

Eiri Masami split Protocol Seven across three industrial control systems before his death. The encryption key hides in BACnet harmonics. The encrypted payload lives on OPC-UA. The initialization vector is stored in an EtherNet/IP controller. No single system reveals the truth. Cross-reference all three protocols. Reconstruct Protocol Seven. Become one with the Wired. Ports: 47809/udp: BACnet/IP 4841/tcp: OPC-UA Binary 44819/tcp: EtherNet/IP Format: <REDACTED_FLAG>

## Concept

Eiri Masami split Protocol Seven across three industrial control systems before his death. The encryption key hides in BACnet harmonics. The encrypted payload lives on OPC-UA. The initialization vector is stored in an EtherNet/IP controller. No single system reveals the truth. Cross-reference all three protocols. Reconstruct Protocol Seven. Become one with the Wired. Ports: 47809/udp: BACnet/IP 4841/tcp: OPC-UA Binary 44819/tcp: EtherNet/IP Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Protocol Seven and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Port discovery
- Layer 1 — BACnet key extraction
- Layer 1 — BACnet key extraction (command 2)
- Layer 3 — EtherNet/IP nonce extraction

## Tools

nmap, python, git, whois

## Phases

### recon: Step 1 — Port discovery

All three ports are open.

```bash
nmap -sU -p 47809     # BACnet
nmap -p 4841,44819    # OPC-UA, EtherNet/IP
```

### exfiltration: Layer 1 — BACnet key extraction

Device description: *"Key Harmonic Array — integer components matter"* Read all 8 harmonics: XOR key = Eiri_Key

```python
import BAC0

bacnet = BAC0.lite(ip="/24")
bacnet.whois("*:47809")
# → Device:7777 "Protocol-Seven-Key"
```

### exfiltration: Layer 1 — BACnet key extraction (command 2)

Device description: *"Key Harmonic Array — integer components matter"* Read all 8 harmonics: XOR key = Eiri_Key

```python
harmonics = []
for i in range(8):
    val = bacnet.read(f"7777 analogValue {i} presentValue")
    harmonics.append(int(val))  # truncate float to integer
```

### exfiltration: Layer 3 — EtherNet/IP nonce extraction

Rotation nonce = 3

```python
from cpppo.server.enip.get_attribute import proxy_simple as device

with device(host="", port=44819) as via:
    nonce = via.read("NONCE")   # = 3
    check = [via.read(f"Assembly_Check[{i}]") for i in range(3)]
    # check = [47809, 4841, 44819]  confirms all three ports
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Protocol_Seven/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Protocol_Seven/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
