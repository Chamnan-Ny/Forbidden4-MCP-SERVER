---
id: challenge-koth-hackers-8cd356
name: KotH Hackers
description: ftp allowed anonymous access, and the flag was in the file .flag: <REDACTED_FLAG> also under ftp was a note file containing:
category: crypto
triggers: [koth hackers, hash_cracking, tryhackme, koth, hackers]
tools: [file, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-3b023d503dfb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# KotH Hackers

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-3b023d503dfb.json` (`TECH-2DF0BA8A016B5186`)
**Source validation:** `imported`

## When to use

- KotH Hackers
- hash_cracking
- TryHackMe

## Steps

### 1. Flag 1: FTP

ftp allowed anonymous access, and the flag was in the file .flag: <REDACTED_FLAG> also under ftp was a note file containing: Documented artifact: Note: Any users with passwords in this list: love sex god secret will be subject to an immediate disciplinary hearing. Any users with other weak passwords will be complained at, loudly. These users are: rcampbell:Robert M. Campbell:Weak password gcrawford:Gerard B. Crawford:Exposing crypto keys, weak password Exposing the company's cryptographic keys is a disciplinary offense. Eugene Belford, CSO

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
