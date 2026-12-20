---
id: challenge-dev-admin-caf9fa
name: Dev Admin
description: Overall difficulty for me: Very easy In this challenge, we can spawn a docker instance:
category: web
triggers: [dev admin, authentication_bypass, guidepoint security oct 27 2022, dev, admin]
tools: [docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a18529b5f546
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dev Admin

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a18529b5f546.json` (`TECH-7BC00CDA7DFB3713`)
**Source validation:** `imported`

## When to use

- Dev Admin
- authentication_bypass
- GuidePoint Security Oct 27 2022

## Steps

### 1. Find the flag

Home page: The reason why it said Not Authorized!, is becase when we go to this page (index.php), it sets a cookie for us! We have a cookie is set, and the key name called dev_session! The %3D is URL encoded, let's decode that: It's a base64 encoded string! Let's decode that via base64 -d! Nice! What if we set the false value to true?? Will I become authorized? To do so, I'll reverse the above processes: (-n for no new line character) Edit the cookie: Then hard refresh the page: (Ctrl + Shift + Documented artifact: ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Dev-Admin] └─# echo "YWRtaW5pc3RyYXRvcjpmYWxzZQ==" | base64 -d administrator:false

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Dev-Admin] └─# echo -n "administrator:true" | base64 YWRtaW5pc3RyYXRvcjp0cnVl

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
