---
id: challenge-php-rce-cheat-sheet-f93bab
name: php rce cheat sheet
description: Public write-up for php rce cheat sheet.
category: pwn
triggers: [php rce cheat sheet, general, unknown, php, rce, cheat, sheet]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-1ecd6ba1b770
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# php rce cheat sheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-1ecd6ba1b770.json` (`TECH-3327F60CE8B4D442`)
**Source validation:** `imported`

## When to use

- php rce cheat sheet
- general
- Unknown

## Steps

### 1. Web Shell

We can access to /?cmd=whoami.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
