---
id: challenge-pumpkinraising-vulnhub-walkthrough-1ae45b
name: PumpkinRaising : Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/pumpkinraising-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # PumpkinRaising : Vulnhub Walkthrough [July 9, 2019](https://www.hackingarticles.in/pumpkinraising-vulnhub-walkthrough/) by PumpkinRaising is another CTF challenge from the series of Mission-Pumpkin v1.0 created by keeping beginners in mind and all credit for this VM goes to Jayanth. This level is all about identifying **4 pumpkin seeds (4 Flags – Seed ID’s)** and gain 
category: web
triggers: [pumpkinraising vulnhub walkthrough, web, pumpkinraising, vulnhub, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-04dd00ea6f08
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PumpkinRaising : Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-04dd00ea6f08.json` (`TECH-6704A10D36288AEE`)
**Source validation:** `imported`

## When to use

- PumpkinRaising : Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/pumpkinraising-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # PumpkinRaising : Vulnhub Walkthrough [July 9, 2019](https://www.hackingarticles.in/pumpkinraising-vulnhub-walkthrough/) by PumpkinRaising is another CTF challenge from the series of Mission-Pumpkin v1.0 created by keeping beginners in mind and all credit for this VM goes to Jayanth. This level is all about identifying **4 pumpkin seeds (4 Flags – Seed ID’s)** and gain access to root and capture the final **Flag.txt** file. You can download it from here: <https:

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
