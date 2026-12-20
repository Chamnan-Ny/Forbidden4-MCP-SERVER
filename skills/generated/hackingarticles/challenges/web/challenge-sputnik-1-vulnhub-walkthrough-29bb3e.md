---
id: challenge-sputnik-1-vulnhub-walkthrough-29bb3e
name: Sputnik 1: Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/sputnik-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Sputnik 1: Vulnhub Walkthrough [May 19, 2019](https://www.hackingarticles.in/sputnik-1-vulnhub-walkthrough/) by Today we will be solving a boot2root lab from Vulnhub called Sputnick:1. This lab, like many others, is a good way to keep your penetration testing skills sharp while getting some variety. **Level:** Easy **Task:** To find flag.txt ### Table of Content **Scanning*
category: web
triggers: [sputnik 1 vulnhub walkthrough, web, sputnik, vulnhub, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-26432de02daf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sputnik 1: Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-26432de02daf.json` (`TECH-61D9C9090E48853F`)
**Source validation:** `imported`

## When to use

- Sputnik 1: Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/sputnik-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Sputnik 1: Vulnhub Walkthrough [May 19, 2019](https://www.hackingarticles.in/sputnik-1-vulnhub-walkthrough/) by Today we will be solving a boot2root lab from Vulnhub called Sputnick:1. This lab, like many others, is a good way to keep your penetration testing skills sharp while getting some variety. **Level:** Easy **Task:** To find flag.txt ### Table of Content **Scanning** * Open ports and Running services (Nmap) **Enumeration** * Web Directory search

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
