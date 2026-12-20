---
id: challenge-vulnhub-rootthis-1-walkthrough-b3c4e5
name: Vulnhub: RootThis: 1 Walkthrough
description: > Source: https://www.hackingarticles.in/vulnhub-rootthis-1-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Vulnhub: RootThis: 1 Walkthrough [March 1, 2019](https://www.hackingarticles.in/vulnhub-rootthis-1-walkthrough/) by Hello friends! Today we are going to take another boot2root challenge known as root this. The credit for making this VM machine goes to “Fred Wemeijer” and it is another boot2root challenge in which our goal is to get root access to complete the challenge. Yo
category: web
triggers: [vulnhub rootthis 1 walkthrough, web, vulnhub, rootthis, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-ca4d74fab7c6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Vulnhub: RootThis: 1 Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-ca4d74fab7c6.json` (`TECH-BF178E50AA3EA6CD`)
**Source validation:** `imported`

## When to use

- Vulnhub: RootThis: 1 Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/vulnhub-rootthis-1-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Vulnhub: RootThis: 1 Walkthrough [March 1, 2019](https://www.hackingarticles.in/vulnhub-rootthis-1-walkthrough/) by Hello friends! Today we are going to take another boot2root challenge known as root this. The credit for making this VM machine goes to “Fred Wemeijer” and it is another boot2root challenge in which our goal is to get root access to complete the challenge. You can download this VM **[here](https://www.vulnhub.com/entry/rootthis-1,272/#download)**. **S

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
