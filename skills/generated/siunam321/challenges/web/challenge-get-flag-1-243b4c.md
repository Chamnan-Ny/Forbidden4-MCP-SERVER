---
id: challenge-get-flag-1-243b4c
name: get flag 1
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [get flag 1, ssrf, unknown, get, flag]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-d13a08a6fc01
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# get flag 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d13a08a6fc01.json` (`TECH-EE21BB477C152C24`)
**Source validation:** `imported`

## When to use

- get flag 1
- ssrf
- Unknown

## Steps

### 1. Enumeration

Home page: View source page: As you can see, it's a simple HTML form. When we clicked the "Submit" button, it'll send a GET request to /getUrl, with parameter url. Let's try to send something: In here, our supplied URL is reflected to the web page!

**Expected:** [...] URL Form Enter URL: Submit [...]

### 2. Exploitation

Armed with above information, it seems like it may be vulnerable to SSRF (Server-Side Request Forgery)! Which means we can try to reach internal services! Umm... What?? It should reach to the internal service on port 9001... Maybe there are some filters?? If so, we can try to bypass that. According to HackTricks, we can use the following payload to bypass it: After some trial and error, this payload works! This payload 127.1 is the same as 127.0.0.1, which is localhost. Nice! We got the flag! Fl

**Expected:** http://127.1:9001/flag.txt

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
