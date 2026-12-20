---
id: challenge-mercy-vulnhub-walkthrough-75ae93
name: Mercy: Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/mercy-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Mercy: Vulnhub Walkthrough [November 25, 2018](https://www.hackingarticles.in/mercy-vulnhub-walkthrough/) by MERCY is a machine dedicated to Offensive Security for the PWK course. MERCY is a name-play and has nothing to do with the contents of the vulnerable machine. You can download the Mercy vulnerable lab from [here](https://drive.google.com/uc?id=1YzsW1lCKjo_WEr6Pk511DXQBFy
category: web
triggers: [mercy vulnhub walkthrough, web, mercy, vulnhub, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-6fe4bb2c1821
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Mercy: Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-6fe4bb2c1821.json` (`TECH-C5BB774B758974E8`)
**Source validation:** `imported`

## When to use

- Mercy: Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/mercy-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Mercy: Vulnhub Walkthrough [November 25, 2018](https://www.hackingarticles.in/mercy-vulnhub-walkthrough/) by MERCY is a machine dedicated to Offensive Security for the PWK course. MERCY is a name-play and has nothing to do with the contents of the vulnerable machine. You can download the Mercy vulnerable lab from [here](https://drive.google.com/uc?id=1YzsW1lCKjo_WEr6Pk511DXQBFyMMR14y&export=download). The challenge is to get root on the Targeted Virtual Machine and read

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
