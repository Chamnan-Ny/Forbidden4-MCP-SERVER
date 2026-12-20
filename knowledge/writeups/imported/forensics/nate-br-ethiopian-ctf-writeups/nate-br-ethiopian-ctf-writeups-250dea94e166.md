# DNS Exfiltration — PCAP Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C934271F3F0C6A3E`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/forensics/DNS Exfiltration — PCAP Analysis.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/forensics/DNS%20Exfiltration%20—%20PCAP%20Analysis.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** BunaByte
**Difficulty:** 

## Description

A packet capture of DNS traffic contains data exfiltrated through base64-encoded subdomains. The goal is to spot the suspicious queries and reconstruct the exfiltrated flag. Files: capture.zip → capture.pcap

## Concept

A packet capture of DNS traffic contains data exfiltrated through base64-encoded subdomains. The goal is to spot the suspicious queries and reconstruct the exfiltrated flag. Files: capture.zip → capture.pcap

## Objective

Reproduce the documented solution for DNS Exfiltration — PCAP Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Extract All DNS Queries
- 2. Extract All DNS Queries (command 2)
- 4. Base64-Decode the Subdomains

## Tools

python, file, tshark

## Phases

### exfiltration: 2. Extract All DNS Queries

Most queries are normal (google, microsoft, github, etc.), but several go to suspicious analytics/telemetry domains with base64-like subdomains:

```bash
tshark -r capture.pcap -Y "dns" -T fields -e frame.number \
    -e dns.qry.name
```

### exfiltration: 2. Extract All DNS Queries (command 2)

Most queries are normal (google, microsoft, github, etc.), but several go to suspicious analytics/telemetry domains with base64-like subdomains:

Documented artifact:
Frame  13: [REDACTED].data.cdn-analytics.net
Frame  25: aGVsbG8gd29ybGQ.tracker.analytics-cdn.net
Frame  31: [REDACTED].data.cdn-analytics.net
Frame  49: [REDACTED].data.cdn-analytics.net
Frame  58: dGhpcyBpcyBmYWtl.update.telemetry-service.com
Frame  95: bm90IHRoZSBmbGFn.cdn.metrics-collector.io

### exploitation: 4. Base64-Decode the Subdomains

Individual decoding: The trick: the subdomains are fragments of a single base64 string — they must be concatenated before decoding. Output:

```python
import base64
parts = ['[REDACTED]', '[REDACTED]', '[REDACTED]']
concat = ''.join(parts)
print(base64.b64decode(concat + '==').decode())
```

**Expected:** [REDACTED]      -> [REDACTED]        (readable - flag start)
[REDACTED]    -> binary junk    (partial - mid flag)
[REDACTED]      -> binary junk    (partial - end flag)
...
[REDACTED]

## Lessons Learned

- DNS traffic analysis — using tshark to filter and extract DNS queries from a pcap capture.
- Exfiltration detection — identifying suspicious DNS queries that use base64-encoded subdomains to hide data.
- Domain analysis — distinguishing normal DNS traffic from attacker-controlled domains used for data exfiltration.
- Fragment reconstruction — base64 fragments must be concatenated before decoding, not decoded individually.
- Decoy recognition — filtering out intentionally misleading subdomains ("hello world", "this is fake", "not the flag").

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/forensics/DNS Exfiltration — PCAP Analysis.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/forensics/DNS%20Exfiltration%20—%20PCAP%20Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
