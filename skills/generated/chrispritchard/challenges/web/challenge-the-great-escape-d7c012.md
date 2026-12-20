---
id: challenge-the-great-escape-d7c012
name: The Great Escape (21f3bb)
description: Overall, probably one of the more fun rooms in recent times for me. SSRF into OS Command Injection into Git history crawling was special, port knocking and docker remote management plus a container escape was also cool. And even the initial enumeration, as frustrating as it was, *felt* more logical/puzzle-like than the normal dumb enumeration. All props to the creator.
category: web
triggers: [the great escape, ssrf, tryhackme, great, escape]
tools: [nmap, gobuster, ffuf, dirb, burpsuite, curl, wget, netcat, file, hydra, git, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-06c27697ed63
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Great Escape

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-06c27697ed63.json` (`TECH-FA789DDA2750FDD3`)
**Source validation:** `imported`

## When to use

- The Great Escape
- ssrf
- TryHackMe

## Steps

### 1. First steps with Recon

1. enumeration revealed 22 and 80. version scanning took a *while*, which later I discovered was because that 22 port is running endlessh, a ssh tarpit. 2. on 80 was a photo website, abd basic enumeration revealed: it had two links, courses and admin, both of which redirected to a login page. there was a signup link that was disabled. requests to login went via a /api/login method. /api/ had nothing to see here. there were numerous webpacked javascript files: i found the message 'if you can see

**Expected:** revealed 22 and 80.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
