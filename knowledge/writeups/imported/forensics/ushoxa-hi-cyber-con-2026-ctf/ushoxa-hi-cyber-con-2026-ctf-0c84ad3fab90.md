# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74BD50101DB94442`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Ghost in the Wire/solve/solve.py
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20the%20Wire/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Ghost in the Wire - rebuild the ICMP covert channel.
usage: python3 solve.py ghost_traffic.pcap

## Concept

Ghost in the Wire - rebuild the ICMP covert channel.
usage: python3 solve.py ghost_traffic.pcap

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- forensics
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Ghost in the Wire - rebuild the ICMP covert channel.
usage: python3 solve.py ghost_traffic.pcap

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Ghost in the Wire - rebuild the ICMP covert channel.
usage: python3 solve.py ghost_traffic.pcap"""
import sys
from scapy.all import rdpcap, IP, ICMP, Raw

pkts = rdpcap(sys.argv[1])
streams = {}
for p in pkts:
    if IP in p and ICMP in p and p[ICMP].type == 8:          # echo requests only
        key = (p[IP].src, p[IP].dst)
        payload = bytes(p[Raw].load) if Raw in p else b""
        streams.setdefault(key, []).append((p[ICMP].seq, p[ICMP].id, payload))

for (src, dst), lst in streams.items():
    print(f"{src} -> {dst}: {len(lst)} packets, ids={sorted({i for _, i, _ in lst})}")
    for seq, _, pl in sorted(lst)[:5]:
        print(f"   seq={seq} payload={pl[:40]!r}")

# the covert stream is the one carrying exactly 1 byte per packet
for key, lst in streams.items():
    if all(len(pl) == 1 for _, _, pl in lst):
        msg = b"".join(pl for _, _, pl in sorted(lst)).decode()
        print("\nCovert stream", key, "->", msg)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Ghost in the Wire/solve/solve.py`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Ghost%20in%20the%20Wire/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
