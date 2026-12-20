---
id: challenge-spookifier-d4e880
name: Spookifier (34b18d)
description: Public ctf 11 write-up for Spookifier.
category: web
triggers: [spookifier, general, ctf 11]
tools: []
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-781a56adfccc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Spookifier

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-781a56adfccc.json` (`TECH-8EE60BFA1E33C12A`)
**Source validation:** `imported`

## When to use

- Spookifier
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: ${self.module.cache.util.os.popen('cat /flag.txt').read()}

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
