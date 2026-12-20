---
id: challenge-so-simple-1-vulnhub-walkthrough-bc9769
name: So Simple:1 Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/so-simple1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # So Simple:1 Vulnhub Walkthrough [August 12, 2020](https://www.hackingarticles.in/so-simple1-vulnhub-walkthrough/) by So Simple is a beginner level vulnerable box created by @roelvb79, with some rabbit holes and good methodologies to easily understand how a pentester has to run public exploits work in OSCP-like VMs. ### **Table of Content** 1. **Reconnaissance** 1. Arp-scan
category: web
triggers: [so simple 1 vulnhub walkthrough, web, simple, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-57faa040a37b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# So Simple:1 Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-57faa040a37b.json` (`TECH-3F52E4CB4FD024E2`)
**Source validation:** `imported`

## When to use

- So Simple:1 Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/so-simple1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # So Simple:1 Vulnhub Walkthrough [August 12, 2020](https://www.hackingarticles.in/so-simple1-vulnhub-walkthrough/) by So Simple is a beginner level vulnerable box created by @roelvb79, with some rabbit holes and good methodologies to easily understand how a pentester has to run public exploits work in OSCP-like VMs. ### **Table of Content** 1. **Reconnaissance** 1. Arp-scan to detect system IP 2. Nmap to detect open ports 3. Wpscan to enumerate wor

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
