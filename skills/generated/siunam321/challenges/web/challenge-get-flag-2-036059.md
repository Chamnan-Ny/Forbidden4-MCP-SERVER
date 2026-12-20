---
id: challenge-get-flag-2-036059
name: get flag 2
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [get flag 2, ssrf, unknown, get, flag]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-2d3a8461ff93
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# get flag 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-2d3a8461ff93.json` (`TECH-E5476AB053C84D6D`)
**Source validation:** `imported`

## When to use

- get flag 2
- ssrf
- Unknown

## Steps

### 1. Enumeration

Home page: So this challenge is almost the same as the "get flag 1" challenge, which is a SSRF localhost filter bypass. When we clicked the "Submit" button, it'll send a GET request to /getUrl, with parameter url: In "get flag 1", we used the following payload to bypass the localhost filter: However, it won't work in this challenge. Again, refer to HackTricks: After some trial and error, this bypass works: If I recall correctly, the [::] is the representation of IPv6's localhost. We got the flag

**Expected:** http://127.1:9001/flag.txt ... http://[::]:9001/flag.txt

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
