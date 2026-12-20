---
id: challenge-web-cache-poisoning-via-ambiguous-requests-64ea90
name: Web cache poisoning via ambiguous requests
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning via ambiguous requests! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning via ambiguous requests, general, unknown, web, cache, poisoning, ambiguous, requests]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-de2490be599d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning via ambiguous requests

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-de2490be599d.json` (`TECH-8BB22A813B7A08C5`)
**Source validation:** `imported`

## When to use

- Web cache poisoning via ambiguous requests
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that the back-end application will handle Host HTTP header. Let's send the / GET request to Burp Repeater: Then, we can try to modify the Host header. For example, we can try to input any domain: As you can see, it responses a HTTP status 504 Gateway Timeout, and our input is being reflected. Also, after testing it, I found that our requests had been cached: Let's add an arbitrary query parameter to your requests to serve as a cache buster: If we want a

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
