---
id: challenge-gotta-catch-em-all-14d967
name: Gotta Catch'em All!
description: ==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null
category: misc
triggers: [gotta catch em all, general, unknown, gotta, catch, all]
tools: []
artifacts: [.txt, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-63f242811db5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Gotta Catch'em All!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-63f242811db5.json` (`TECH-FEEA54C6E91FDA3E`)
**Source validation:** `imported`

## When to use

- Gotta Catch'em All!
- general
- Unknown

## Steps

### 1. ssh

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
unzip P0kEmOn.zip
```

**Expected:** locate water-type ... ### root `ash:pikapika` ... ==Pikachu!== - Find the Grass-Type Pokemon*<REDACTED_FLAG>* - Find the Water-Type Pokemon*<REDACTED_FLAG>* - Find the Fire-Type Pokemon*<REDACTED_FLAG>* - Who is Root's Favorite Pokemon?*Pikachu!* [[CTF collection Vol.2]]

### 2. ssh (command 2)

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
cat /var/www/html/water-type.txt
```

**Expected:** locate water-type ... ### root `ash:pikapika` ... ==Pikachu!== - Find the Grass-Type Pokemon*<REDACTED_FLAG>* - Find the Water-Type Pokemon*<REDACTED_FLAG>* - Find the Fire-Type Pokemon*<REDACTED_FLAG>* - Who is Root's Favorite Pokemon?*Pikachu!* [[CTF collection Vol.2]]

### 3. ssh (command 3)

==pokemon:hack_the_pokemon== (found in source code at the last) 50 6f 4b 65 4d 6f 4e 7b 42 75 6c 62 61 73 61 75 72 7d ==<REDACTED_FLAG>== or ==shift 14 <REDACTED_FLAG>== find / -name fire-type.txt 2>/dev/null

```bash
find / -name water-type.txt 2>/dev/null
```

**Expected:** locate water-type ... ### root `ash:pikapika` ... ==Pikachu!== - Find the Grass-Type Pokemon*<REDACTED_FLAG>* - Find the Water-Type Pokemon*<REDACTED_FLAG>* - Find the Fire-Type Pokemon*<REDACTED_FLAG>* - Who is Root's Favorite Pokemon?*Pikachu!* [[CTF collection Vol.2]]

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
