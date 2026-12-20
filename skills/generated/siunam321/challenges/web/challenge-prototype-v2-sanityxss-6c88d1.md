---
id: challenge-prototype-v2-sanityxss-6c88d1
name: protoTYPE:v2 - sanityXSS
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ Challenge difficulty: ★★☆☆☆
category: web
triggers: [prototype v2 - sanityxss, xss, hkcert ctf 2022, prototype, sanityxss]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-d1fbd4a682b9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# protoTYPE:v2 - sanityXSS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d1fbd4a682b9.json` (`TECH-892AD3496FE6771D`)
**Source validation:** `imported`

## When to use

- protoTYPE:v2 - sanityXSS
- xss
- HKCERT CTF 2022

## Steps

### 1. Find the flag

In the home page, we can Edit the album, and report abuse! Edit: We're allow to edit the URL! Which very likely can be abused to XSS (Cross-Site Scripting)! Report Abuse: In here, we can send an abuse ticket, and an admin will inspect that! Let's use Webhook.site to capture the admin requests! Then send an abuse ticket: We received a GET request! User-Agent: Hmm... The referer looks sussy: http://prototype:3000/ It's local, maybe it's vulnerable to SSRF (Server-Side Request Forgery)? However, I Documented artifact:

**Expected:** Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
