---
id: challenge-attaaaaack-1-13-409dd1
name: Attaaaaack 1 - 13
description: 161 solves / 100 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: forensics
triggers: [attaaaaack 1 - 13, memory_forensics, crewctf 2023, attaaaaack]
tools: [strings, file, volatility]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-d692c5ae1447
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Attaaaaack 1 - 13

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d692c5ae1447.json` (`TECH-09BFC31DB8B0CB17`)
**Source validation:** `imported`

## When to use

- Attaaaaack 1 - 13
- memory_forensics
- CrewCTF 2023

## Steps

### 1. Find the flag

Armed with Attaaaaack2 - 7's information, we could guess that the runddl.exe is a *keylogger* malware, as we found that it'll retrieve the status of the keyboard (Attaaaaack7). If it's a keylogger, all the key strokes should send to a Command and Control (C2) server and exfiltrate all the key strokes. So, we can try to find all outbound connections and see if it's any weird domains/IP addresses. However, in volatility2, besides plugin netscan (Which is the output of netstat), other listing netwo

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Attaaaaack)-[2023.07.08|22:44:21(HKT)] └> python2 /opt/volatility/vol.py --profile=Win7SP1x86_23418 -f memdump.raw dumpfiles --dump-dir=runddl -Q 0x000000003ea44038 [...] ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Attaaaaack)-[2023.07.08|22:44:41(HKT)] └> mv runddl/file.None.0x8436b6f0.img runddl/runddl.exe

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
