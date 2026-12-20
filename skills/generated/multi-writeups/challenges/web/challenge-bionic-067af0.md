---
id: challenge-bionic-067af0
name: Bionic
description: After navigating to consteallations.page (might be a dead link). And we are greeted by this webpage: Very nice stars, what can we do here? Well run webctf:
category: web
triggers: [bionic, general, unknown]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-2f19129aa846
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bionic

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-2f19129aa846.json` (`TECH-1CDE7900721E190D`)
**Source validation:** `imported`

## When to use

- Bionic
- general
- Unknown

## Steps

### 1. The research

After navigating to consteallations.page (might be a dead link). And we are greeted by this webpage: Very nice stars, what can we do here? Well run webctf:

**Expected:** webctf https://constellations.page ============= COMMENTS ============= [+] 1 : Vela, can we please stop sharing our version control software out on the public internet? [+] 2 : Bootstrap core CSS [+] 3 : Custom fonts for this template [+] 4 : Custom styles for this template [+] 5 : Navigation [+] 6 : Header [+] 7 : About Section [+] 8 : Projects Section [+] 9 : Featured Project Row [+] 11 : Project Two Row [+] 12 : Contact Section [+] 13 : Footer [+] 14 : Bootstrap core JavaScript [+] 15 : Plug

### 2. R.U.R

Rossums Universal Robots - A book by Karel Čapek about the dangers of technology, and also where the word robot comes from. Why am I saying this? Documented artifact: User-agent: * Disallow: /meet-the-team.html <REDACTED_FLAG> # this flag is for `Bionic`

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
