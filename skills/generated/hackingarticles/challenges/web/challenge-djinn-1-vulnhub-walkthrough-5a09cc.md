---
id: challenge-djinn-1-vulnhub-walkthrough-5a09cc
name: djinn:1 Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/djinn1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # djinn:1 Vulnhub Walkthrough [November 27, 2019](https://www.hackingarticles.in/djinn1-vulnhub-walkthrough/) by Hello guys, today we will face an Intermediate challenge. Introducing the djinn: 1 virtual machine, created by “[0xmzfr](https://twitter.com/@0xmzfr)” and available on Vulnhub. This is another Capture the Flag Style Challenge where we have to escalate privileges to th
category: web
triggers: [djinn 1 vulnhub walkthrough, web, djinn, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-f626d379e270
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# djinn:1 Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-f626d379e270.json` (`TECH-E1A39F8E7D8DC75A`)
**Source validation:** `imported`

## When to use

- djinn:1 Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/djinn1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # djinn:1 Vulnhub Walkthrough [November 27, 2019](https://www.hackingarticles.in/djinn1-vulnhub-walkthrough/) by Hello guys, today we will face an Intermediate challenge. Introducing the djinn: 1 virtual machine, created by “[0xmzfr](https://twitter.com/@0xmzfr)” and available on Vulnhub. This is another Capture the Flag Style Challenge where we have to escalate privileges to the “root user” and find 2 flags to complete the challenge. Since these labs are available on th

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
