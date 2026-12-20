---
id: challenge-escalate-linux-vulnhub-walkthrough-part-1-f4a67e
name: Escalate_Linux: Vulnhub Walkthrough (Part 1)
description: > Source: https://www.hackingarticles.in/escalate_linux-vulnhub-walkthrough-part-1/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Escalate_Linux: Vulnhub Walkthrough (Part 1) [July 11, 2019](https://www.hackingarticles.in/escalate_linux-vulnhub-walkthrough-part-1/) by Escalate_Linux is an intentionally developed Linux vulnerable virtual machine. The main focus of this machine is to learn Linux Post Exploitation (Privilege Escalation) Techniques. The credit for making this VM machine goes t
category: web
triggers: [escalate_linux vulnhub walkthrough part 1, web, escalate_linux, vulnhub, walkthrough, part]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-992d8e5d7fd3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Escalate_Linux: Vulnhub Walkthrough (Part 1)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-992d8e5d7fd3.json` (`TECH-4B31556F10EB25E2`)
**Source validation:** `imported`

## When to use

- Escalate_Linux: Vulnhub Walkthrough (Part 1)
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/escalate_linux-vulnhub-walkthrough-part-1/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Escalate_Linux: Vulnhub Walkthrough (Part 1) [July 11, 2019](https://www.hackingarticles.in/escalate_linux-vulnhub-walkthrough-part-1/) by Escalate_Linux is an intentionally developed Linux vulnerable virtual machine. The main focus of this machine is to learn Linux Post Exploitation (Privilege Escalation) Techniques. The credit for making this VM machine goes to “Manish Gupta” and it is a boot2root challenge where the creator of this machine wants us to

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
