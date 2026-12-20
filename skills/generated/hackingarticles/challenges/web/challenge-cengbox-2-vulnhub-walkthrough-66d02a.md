---
id: challenge-cengbox-2-vulnhub-walkthrough-66d02a
name: CengBox: 2: Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/cengbox-2-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # CengBox: 2: Vulnhub Walkthrough [September 20, 2020](https://www.hackingarticles.in/cengbox-2-vulnhub-walkthrough/) by Today we are going to crack this vulnerable machine called CengBox: 2. It is created by **[Arslan Bilecen](https://twitter.com/arslanblcn_).** This is a Capture the Flag type of challenge. It contains two flags that are accessible after gaining a limited se
category: web
triggers: [cengbox 2 vulnhub walkthrough, web, cengbox, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-51482a7cbbb1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CengBox: 2: Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-51482a7cbbb1.json` (`TECH-AA23E43DC866245E`)
**Source validation:** `imported`

## When to use

- CengBox: 2: Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/cengbox-2-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # CengBox: 2: Vulnhub Walkthrough [September 20, 2020](https://www.hackingarticles.in/cengbox-2-vulnhub-walkthrough/) by Today we are going to crack this vulnerable machine called CengBox: 2. It is created by **[Arslan Bilecen](https://twitter.com/arslanblcn_).** This is a Capture the Flag type of challenge. It contains two flags that are accessible after gaining a limited session and a root level privilege on the machine. It is an Intermediate level machine. Download

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
