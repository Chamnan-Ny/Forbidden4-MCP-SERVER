---
id: challenge-digitalworld-local-torment-vulnhub-walkthrough-5ec50c
name: digitalworld.local:Torment Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/digitalworld-localtorment-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # digitalworld.local:Torment Vulnhub Walkthrough [August 5, 2019](https://www.hackingarticles.in/digitalworld-localtorment-vulnhub-walkthrough/) by In this Article, we are going to take a new challenge Torment, which is a lab of the series digitalworld. The credit for making this VM machine goes to “Donavan” and it’s another boot2root challenge where we have t
category: web
triggers: [digitalworld.local torment vulnhub walkthrough, web, digitalworld.local, torment, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-350276a04aa6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# digitalworld.local:Torment Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-350276a04aa6.json` (`TECH-B038A4C632B2DEE8`)
**Source validation:** `imported`

## When to use

- digitalworld.local:Torment Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/digitalworld-localtorment-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # digitalworld.local:Torment Vulnhub Walkthrough [August 5, 2019](https://www.hackingarticles.in/digitalworld-localtorment-vulnhub-walkthrough/) by In this Article, we are going to take a new challenge Torment, which is a lab of the series digitalworld. The credit for making this VM machine goes to “Donavan” and it’s another boot2root challenge where we have to root the server and capture the flag to complete the challenge. You can download this VM **[h

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
