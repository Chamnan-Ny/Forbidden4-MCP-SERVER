---
id: challenge-baking-warmup-1088-solves-50-points-204a0d
name: Baking (warmup, 1088 solves, 50 points)
description: On the website you have an oven with different items to choose from, one being Magic Cookies. Choose Magic Cookies and use Inspect to bring up the dev tools. You need to change the cookie date to get the cookies to finish baking. The cookie value is in base64. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjMsIDEzOjU5OjEwIn0= Converts to {"recipe": "Magic Cookies", "time": "10/12/2022, 13:29:27"} Change the date to 2022 and paste the base64 code back into the cookie in the dev tools. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjIsIDEzOjI5OjI3In0= Refresh the page
category: misc
triggers: [baking warmup 1088 solves 50 points, encoding, 2023 huntress ct, baking, warmup, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-b8b49c6dad66
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Baking (warmup, 1088 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-b8b49c6dad66.json` (`TECH-6D9AC93B399C1BCA`)
**Source validation:** `imported`

## When to use

- Baking (warmup, 1088 solves, 50 points)
- encoding
- 2023 Huntress Ct

## Steps

### 1. Solution

On the website you have an oven with different items to choose from, one being Magic Cookies. Choose Magic Cookies and use Inspect to bring up the dev tools. You need to change the cookie date to get the cookies to finish baking. The cookie value is in base64. eyJyZWNpcGUiOiAiTWFnaWMgQ29va2llcyIsICJ0aW1lIjogIjEwLzEyLzIwMjMsIDEzOjU5OjEwIn0= Converts to {"recipe": "Magic Cookies", "time": "10/12/2022, 13:29:27"} Change the date to 2022 and paste the base64 code back into the cookie in the dev tool

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
