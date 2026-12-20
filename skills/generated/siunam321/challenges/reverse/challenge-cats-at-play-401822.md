---
id: challenge-cats-at-play-401822
name: Cats At Play
description: My cat has decided to become a programmer. What a silly guy!
category: reverse
triggers: [cats at play, general, ritsec ctf 2023, cats, play]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-41b0641059c0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cats At Play

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-41b0641059c0.json` (`TECH-60397964B677017B`)
**Source validation:** `imported`

## When to use

- Cats At Play
- general
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's an 32-bit executable for Windows. As the challenge's title suggested, let's use strings and grep to find the flag! The strings will list out all the strings inside that file. The grep -E '^RS' will grab anything that starts with RS. Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Reversing/Cats-At-Play)-[2023.04.01|18:39:26(HKT)]
└> file meow.exe
meow.exe: PE32 executable (console) Intel 80386, for MS Windows, 4 sections
```

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's an 32-bit executable for Windows. As the challenge's title suggested, let's use strings and grep to find the flag! The strings will list out all the strings inside that file. The grep -E '^RS' will grab anything that starts with RS. Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Reversing/Cats-At-Play)-[2023.04.01|18:40:44(HKT)]
└> strings meow.exe | grep -E '^RS'
<REDACTED_FLAG>
```

## Placeholders to review

`RITSEC`, `HKT`, `PE32`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
