---
id: challenge-sp-ike-vulnhub-lab-walkthrough-68a201
name: SP ike: Vulnhub Lab Walkthrough
description: > Source: https://www.hackingarticles.in/sp-ike-vulnhub-lab-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # SP ike: Vulnhub Lab Walkthrough [May 1, 2019](https://www.hackingarticles.in/sp-ike-vulnhub-lab-walkthrough/) by Hello friends! Today we are going to take another CTF challenge known as “SP ike”. The credit for making this VM machine goes to “Daniel Solstad”. Our goal is to get flags to complete the challenge. Security Level: Intermediate ### **Penetrating Methodology:** *
category: web
triggers: [sp ike vulnhub lab walkthrough, web, ike, vulnhub, lab, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-5b09dae5f01c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SP ike: Vulnhub Lab Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-5b09dae5f01c.json` (`TECH-D68E9051F650B720`)
**Source validation:** `imported`

## When to use

- SP ike: Vulnhub Lab Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/sp-ike-vulnhub-lab-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # SP ike: Vulnhub Lab Walkthrough [May 1, 2019](https://www.hackingarticles.in/sp-ike-vulnhub-lab-walkthrough/) by Hello friends! Today we are going to take another CTF challenge known as “SP ike”. The credit for making this VM machine goes to “Daniel Solstad”. Our goal is to get flags to complete the challenge. Security Level: Intermediate ### **Penetrating Methodology:** * Discovering Targets IP * Network scanning (Nmap) * Surfing HTTP service port * Conf

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
