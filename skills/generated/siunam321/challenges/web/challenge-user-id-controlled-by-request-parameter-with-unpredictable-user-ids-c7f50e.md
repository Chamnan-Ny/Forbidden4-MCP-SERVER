---
id: challenge-user-id-controlled-by-request-parameter-with-unpredictable-user-ids-c7f50e
name: User ID controlled by request parameter, with unpredictable user IDs
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter, with unpredictable user IDs! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [user id controlled by request parameter with unpredictable u, general, unknown, user, controlled, request, parameter, unpredictable, ids]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ee85a67101d7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User ID controlled by request parameter, with unpredictable user IDs

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ee85a67101d7.json` (`TECH-E107C2AC9A47AFF8`)
**Source validation:** `imported`

## When to use

- User ID controlled by request parameter, with unpredictable user IDs
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the previous lab, we found that the My account link is supplying an id GET parameter, let's view the source again: This time, it's using an GUID(Globally Unique Identifier). Hmm... It seems like we couldn't guess another user... Let's explore this site: In the home page, we can view other people's posts: And you can see, it includes the author's name! Let's view the source again: Oh! We found carlos GUID: 2603c122-a7b8-4bda-b0eb-780b8fbc5016!! Now we can use h Documented artifact: carlos | 16 November 2022

**Expected:** [...] Home| My account| Log out| [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
