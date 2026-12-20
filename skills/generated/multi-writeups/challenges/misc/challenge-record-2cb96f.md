---
id: challenge-record-2cb96f
name: Record
description: I started with looking for other subdomains but didn't find anything, so I started looking at the dns record of the domain heroctf.fr and found the flag in the TXT record. You can use this command to get the flag dig heroctf.fr TXT Or use this website, https://dnsdumpster.com/
category: misc
triggers: [record, networking, heroctf 2021]
tools: [dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: blackviking27-ctfs-db469a60d2b1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Record

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-db469a60d2b1.json` (`TECH-4F0F0B41E2B800DA`)
**Source validation:** `imported`

## When to use

- Record
- networking
- HeroCTF 2021

## Steps

### 1. Solution

I started with looking for other subdomains but didn't find anything, so I started looking at the dns record of the domain heroctf.fr and found the flag in the TXT record. You can use this command to get the flag dig heroctf.fr TXT Or use this website, https://dnsdumpster.com/

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
