---
id: challenge-matchtheregex-faf8ce
name: MatchTheRegex
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [matchtheregex, general, picoctf]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f8decf948b83
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# MatchTheRegex

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f8decf948b83.json` (`TECH-2E1D7C3863458A4F`)
**Source validation:** `imported`

## When to use

- MatchTheRegex
- general
- picoCTF

## Steps

### 1. Enumeration

Home page: View source page: In here, we see there's a HTML form. It has 1 parameter: input. When we submit it, it'll run a JavaScript function send_request(). In the JavaScript code, we see it's using fetch() JavaScript API to send a GET request to /flag, with parameter input. Most importantly, it has a JavaScript comment:* Based on my experience, the ^ is regurlar expression (regex) start with character. The regex pattern starts with a p letter, and ends with a F letter. That being said, it ne

```bash
// ^p.....F!?
```

**Expected:** [...] SUBMIT function send_request() { let val = document.getElementById("name").value; // ^p.....F!? fetch(`/flag?input=${val}`) .then(res => res.text()) .then(res => { const res_json = JSON.parse(res); alert(res_json.flag) return false; }) return false; } [...]

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
