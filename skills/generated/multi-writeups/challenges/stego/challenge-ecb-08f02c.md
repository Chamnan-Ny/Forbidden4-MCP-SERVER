---
id: challenge-ecb-08f02c
name: ECB
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: stego
triggers: [ecb, general, unknown]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-9595a61e275e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ECB

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-9595a61e275e.json` (`TECH-4D954772FB53F928`)
**Source validation:** `imported`

## When to use

- ECB
- general
- Unknown

## Steps

### 1. Removing entire blocks

Knowing the format of the cookie (|), in order to impersonate the username admin create a new user called aaaaaaaaadmin and get the cookie and decode it: We can see the pattern \x23U\xE45K\xCB\x21\xC8 created previously with the username that contained only a.\ Then, you can remove the first block of 8B and you will et a valid cookie for the username admin:

**Expected:** \x23U\xE45K\xCB\x21\xC8\xE0Vd8oE\x123\aO\x43T\x32\xD5U\xD4 ... \xE0Vd8oE\x123\aO\x43T\x32\xD5U\xD4

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
