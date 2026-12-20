---
id: challenge-vulnuni-1-0-1-vulnhub-walkthrough-1ad12e
name: VulnUni: 1.0.1: Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/vulnuni-1-0-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # VulnUni: 1.0.1: Vulnhub Walkthrough [April 1, 2020](https://www.hackingarticles.in/vulnuni-1-0-1-vulnhub-walkthrough/) by Hello! Everyone and Welcome to yet another CTF challenge from emaragkos, called ‘VulnUni: 1.0.1,’ which is available online on vulnhub for those who want to increase their skills in penetration testing and Black box testing. **Level:** Easy **Task:**
category: web
triggers: [vulnuni 1.0.1 vulnhub walkthrough, web, vulnuni, vulnhub, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-26f024c2ef4a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# VulnUni: 1.0.1: Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-26f024c2ef4a.json` (`TECH-DD5548FDC92BD5A8`)
**Source validation:** `imported`

## When to use

- VulnUni: 1.0.1: Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/vulnuni-1-0-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # VulnUni: 1.0.1: Vulnhub Walkthrough [April 1, 2020](https://www.hackingarticles.in/vulnuni-1-0-1-vulnhub-walkthrough/) by Hello! Everyone and Welcome to yet another CTF challenge from emaragkos, called ‘VulnUni: 1.0.1,’ which is available online on vulnhub for those who want to increase their skills in penetration testing and Black box testing. **Level:** Easy **Task:** Find user.txt and root.txt in the victim’s machine ### Penetration Methodologies **Scannin

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
