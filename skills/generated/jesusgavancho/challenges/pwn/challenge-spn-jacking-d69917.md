---
id: challenge-spn-jacking-d69917
name: spn jacking
description: After that, we retrieve the hash of the ticket, so crack it on your local machine:
category: pwn
triggers: [spn jacking, general, unknown, spn, jacking]
tools: [hashcat]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b922bca01218
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# spn jacking

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b922bca01218.json` (`TECH-677B49C0C02A02E3`)
**Source validation:** `imported`

## When to use

- spn jacking
- general
- Unknown

## Steps

### 1. 2. Crack the Hash

After that, we retrieve the hash of the ticket, so crack it on your local machine:

```bash
# -m 13100: Replace it with the appropriate number depending on the algorithm.
hashcat -a 0 -m 13100 hash.txt wordlist.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
