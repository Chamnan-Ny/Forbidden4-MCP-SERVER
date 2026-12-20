---
id: challenge-you-should-die-a21f2b
name: You Should Die
description: Visting the website gives us an marketing website with very less functionality. If we looka the source code we can see this comment, For developper : Do not forget to remove admin.php.bak ! Regards,Security Team --> Navigating to /admin.php.bak gives the file. Looking at the file we can see that the /admin.php (I guessed this file existed because the admin.php.bak was there) is using the logged parameter to check if we are admin or not. Now if we send the request http://chall1.heroctf.fr:9000/admin.php?logged=true we get an alert saying that You are not the admin but we send the same reqeust w
category: web
triggers: [you should die, general, heroctf 2021, should, die]
tools: [curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-95755267069d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# You Should Die

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-95755267069d.json` (`TECH-C804A5748306BBB1`)
**Source validation:** `imported`

## When to use

- You Should Die
- general
- HeroCTF 2021

## Steps

### 1. Solution

Visting the website gives us an marketing website with very less functionality. If we looka the source code we can see this comment, For developper : Do not forget to remove admin.php.bak ! Regards,Security Team --> Navigating to /admin.php.bak gives the file. Looking at the file we can see that the /admin.php (I guessed this file existed because the admin.php.bak was there) is using the logged parameter to check if we are admin or not. Now if we send the request http://chall1.heroctf.fr:9000/ad

**Expected:** gives us an marketing website with very less functionality.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
