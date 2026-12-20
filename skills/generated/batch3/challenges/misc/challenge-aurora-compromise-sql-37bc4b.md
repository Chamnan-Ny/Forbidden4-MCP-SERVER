---
id: challenge-aurora-compromise-sql-37bc4b
name: Aurora Compromise (SQL)
description: DEADFACE has taken responsibility for a partial database hack on a pharmacy tied to Aurora Pharmaceuticals. The hacked data consists of patient data, staff data, and information on drugs and prescriptions. We’ve managed to get a hold of the hacked data. Provide the first and last name of the patient that lives on a street called Hansons Terrace. Submit the flag as: <REDACTED_FLAG>. You are given a PDF file.
category: misc
triggers: [aurora compromise sql, general, 2023 deadface ctf, aurora, compromise, sql]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-cbbb068467ef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Aurora Compromise (SQL)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-cbbb068467ef.json` (`TECH-4786DB16882C0EB3`)
**Source validation:** `imported`

## When to use

- Aurora Compromise (SQL)
- general
- 2023 Deadface CTF

## Steps

### 1. Solution

In the PDF I found the patient database that holds the addresses. Search for Hansons Terrace in the SQL file to get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
