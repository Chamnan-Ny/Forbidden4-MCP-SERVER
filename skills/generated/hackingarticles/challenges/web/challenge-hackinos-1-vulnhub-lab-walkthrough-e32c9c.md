---
id: challenge-hackinos-1-vulnhub-lab-walkthrough-e32c9c
name: HackInOS:1: Vulnhub Lab Walkthrough
description: > Source: https://www.hackingarticles.in/hackinos1-vulnhub-lab-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # HackInOS:1: Vulnhub Lab Walkthrough [March 14, 2019](https://www.hackingarticles.in/hackinos1-vulnhub-lab-walkthrough/) by Hello friends! Today we are going to take another boot2root challenge known as “HackInOS: 1”. The credit for making this VM machine goes to “Fatih Çelik” and it is another boot2root challenge in which our goal is to get root access to complete the c
category: web
triggers: [hackinos 1 vulnhub lab walkthrough, web, hackinos, vulnhub, lab, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-b36748e1a8bf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# HackInOS:1: Vulnhub Lab Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-b36748e1a8bf.json` (`TECH-0AB4D3354008B54F`)
**Source validation:** `imported`

## When to use

- HackInOS:1: Vulnhub Lab Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/hackinos1-vulnhub-lab-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # HackInOS:1: Vulnhub Lab Walkthrough [March 14, 2019](https://www.hackingarticles.in/hackinos1-vulnhub-lab-walkthrough/) by Hello friends! Today we are going to take another boot2root challenge known as “HackInOS: 1”. The credit for making this VM machine goes to “Fatih Çelik” and it is another boot2root challenge in which our goal is to get root access to complete the challenge. You can download this VM [here](https://www.vulnhub.com/entry/hackinos-1,295/#downloa

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
