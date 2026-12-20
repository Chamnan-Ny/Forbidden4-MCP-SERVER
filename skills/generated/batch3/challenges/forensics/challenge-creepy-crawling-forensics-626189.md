---
id: challenge-creepy-crawling-forensics-626189
name: Creepy Crawling (forensics)
description: One of our clients, TGRI, had an SSH server compromised at one of their smaller remote locations. Their only security analyst was fired and “accidentally” deleted information specific to the attack. Thankfully, TGRI still has the PCAP that captured the SSH brute force attack. What SSH protocol did TGRI run that was eventually compromised by DEADFACE? Submit the SSH protocol as the flag: <REDACTED_FLAG> You are given a pcap file
category: forensics
triggers: [creepy crawling forensics, network_forensics, 2023 deadface ctf, creepy, crawling, forensics]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-a20a768a149d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Creepy Crawling (forensics)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-a20a768a149d.json` (`TECH-8849886A7A5DA5CA`)
**Source validation:** `imported`

## When to use

- Creepy Crawling (forensics)
- network_forensics
- 2023 Deadface CTF

## Steps

### 1. Solution

I just searched for SSH as a string and looked at the packets until I found the right one.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
