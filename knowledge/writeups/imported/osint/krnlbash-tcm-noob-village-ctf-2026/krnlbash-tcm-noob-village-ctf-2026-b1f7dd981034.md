# TCM Security: CTF @ DEF CON 2026 — Noob Village

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82D5A3EF1ABE4CA6`
> Repository: krnlbash/tcm-noob-village-ctf-2026
> Original path: Network-Analysis/dns-exfiltration-chunks/writeup.md
> Source: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Network-Analysis/dns-exfiltration-chunks/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** Tcm Noob Village CTF 2026
**Difficulty:** 

## Description

Category: Network Packet Analysis Flag: <REDACTED_FLAG>

## Concept

Category: Network Packet Analysis Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for TCM Security: CTF @ DEF CON 2026 — Noob Village and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Tooling
- Finding the Real Exfil Channel
- Reassembly
- Reassembly (command 2)

## Tools

python, strings

## Phases

### analysis: Tooling

Parsed the capture with Scapy: 57 packets total, mostly DNS queries/answers plus a handful of unrelated TCP/HTTP sessions.

```python
from scapy.all import *
pkts = rdpcap('beacon_in_the_noise.pcap')
for p in pkts:
    print(p.summary())
```

### exfiltration: Finding the Real Exfil Channel

Buried among the decoys were four DNS queries under a distinctly different subdomain, exfil.first-signal.local, each with a numbered, base64-encoded label: The N- prefix on each label is a sequence number, indicating this is chunked/staged exfiltration over DNS — a common technique to smuggle data out through DNS queries by encoding it into subdomain labels (which routinely bypass egress filtering since DNS is rarely blocked outbound).

Documented artifact:
1-Tk9PQntkbnNfY2h1bmtzX3Rl.exfil.first-signal.local
2-bGxfc3Rvcmllc318ZG9tYWlu.exfil.first-signal.local
3-PWV4ZmlsLmZpcnN0LXNpZ25h.exfil.first-signal.local
4-bC5sb2NhbHxjaHVua3M9NA.exfil.first-signal.local

### analysis: Reassembly

Stripped the sequence prefixes, concatenated the four base64 fragments in numeric order (1 → 4), padded, and decoded: Output: The decoded payload contains the flag and its own evidence fields directly — confirming both the exfiltration domain and the chunk count in one shot.

```python
import base64
parts = [
    'Tk9PQntkbnNfY2h1bmtzX3Rl',
    'bGxfc3Rvcmllc318ZG9tYWlu',
    'PWV4ZmlsLmZpcnN0LXNpZ25h',
    'bC5sb2NhbHxjaHVua3M9NA'
]
full = ''.join(parts)
full += '=' * (-len(full) % 4)
print(base64.b64decode(full))
```

**Expected:** Output: The decoded payload contains the flag and its own evidence fields directly — confirming both the exfiltration domain and the chunk count in one shot.

### analysis: Reassembly (command 2)

Stripped the sequence prefixes, concatenated the four base64 fragments in numeric order (1 → 4), padded, and decoded: Output: The decoded payload contains the flag and its own evidence fields directly — confirming both the exfiltration domain and the chunk count in one shot.

Documented artifact:
<REDACTED_FLAG>|domain=exfil.first-signal.local|chunks=4

**Expected:** Output: The decoded payload contains the flag and its own evidence fields directly — confirming both the exfiltration domain and the chunk count in one shot.

## Lessons Learned

- DNS-based exfiltration hides payload data inside subdomain labels, encoded (commonly base64/base32) and split into chunks small enough to fit within DNS label length limits (63 bytes per label).
- A sequence-number prefix (1-, 2-, 3-...) on chunked labels is the reassembly key — order matters, and mis-ordering produces garbage on decode.
- CTF authors will litter a capture with plausible-but-empty decoys (.local/.example.* domains, base64 strings that decode to junk) specifically to slow down naive "decode everything and hope" approaches — the giveaway is usually a distinct, self-consistent subdomain/naming pattern shared only by the

## Source

- Repository: `krnlbash/tcm-noob-village-ctf-2026`
- Path: `Network-Analysis/dns-exfiltration-chunks/writeup.md`
- Commit: `b7718516d5d0adc13db897dfa88b201300f90c8d`
- URL: https://github.com/krnlbash/tcm-noob-village-ctf-2026/blob/b7718516d5d0adc13db897dfa88b201300f90c8d/Network-Analysis/dns-exfiltration-chunks/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
