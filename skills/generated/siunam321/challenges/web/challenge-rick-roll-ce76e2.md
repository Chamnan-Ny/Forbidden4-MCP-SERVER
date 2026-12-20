---
id: challenge-rick-roll-ce76e2
name: Rick Roll
description: I mean, do I need to say more? https://rickroll-web.challenges.ctf.ritsec.club/ NOTE: You will need to combine 5 parts of the flag together NOTE: Each part of the flag is used only once
category: web
triggers: [rick roll, general, ritsec ctf 2023, rick, roll]
tools: [curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e979c07e4658
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Rick Roll

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e979c07e4658.json` (`TECH-7C47B88D46D936F4`)
**Source validation:** `imported`

## When to use

- Rick Roll
- general
- RITSEC CTF 2023

## Steps

### 1. Find the flag

Home page: When we go to /, it'll redirect us to /1.html. Let's view the source page: Nice rickroll. And we found the first part of the flag! _TuRna30unD_ We can also see that in /1.html there's a CSS is loaded via element: 2.css We found 2 more parts! RS{/\/eveRG0nna_ _|3tY0|_|d0vvn Then, in 1.html, we also see that there's a "Don't Sign In" link: Again, view source page: Found the fourth one! _D3s3RTy0u} Next, we also see there's a 1.css CSS file: Found the last part of the flag! G1v3y0uuP Hen

**Expected:** [...] [...] Don't Sign In [...] ... ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023)-[2023.04.01|13:53:12(HKT)] └> curl https://rickroll-web.challenges.ctf.ritsec.club/2.css [...] Hey there you CTF solver, Good job on finding the actual challenge, so the task here is to find flags to complete the first half of the chorus of this song, and you will find the flags around this entire web network in this format,/*[FLAG_PIECE]*/ Heres a piece to get started /*[RS{/\/eveRG0nna_]*/ find the next four parts of t

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
