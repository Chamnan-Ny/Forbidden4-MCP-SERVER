---
id: challenge-get-me-fd5398
name: GET Me
description: Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Challenge static score: 25
category: web
triggers: [get me, general, knightctf 2023, get]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-2b74c028c6a3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# GET Me

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-2b74c028c6a3.json` (`TECH-A03A2D5E610AD2D3`)
**Source validation:** `imported`

## When to use

- GET Me
- general
- KnightCTF 2023

## Steps

### 1. Find the flag

In the challenge's description, we can interact with the API via http://{target_ip}:9009/: Hmm... You can't GET it. So, it's clear that it's referring to HTTP method GET. Maybe we can provide a GET parameter? Nope. How about a POST request? I guess it's not allow POST request? Or it needs a POST request with parameter url? It is! At the first glance, I though that URL is a rabbit hole. However, when I finished the registration process, I found the flag in /user/security: We found the flag! Flag:

**Expected:** ┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:16:07(HKT)] └> curl http://{target_ip}:9009/ {"success":false,"message":"Sorry ! You can't GET it :P"} ... ┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:18:27(HKT)] └> curl 'http://{target_ip}:9009/index.php?success=true' {"success":false,"message":"Sorry ! You can't GET it :P"} ... ┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:23:08(HKT)] └> curl 'http://{target_ip}:9009/index.php' -X POST -d "su

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
