---
id: challenge-gus-52e00e
name: Gus
description: The first place you should have already looked at is the constellations github! Brilliant, time to check out his repos. Right, so development seems to be his own project and might be worth a look! Whenever doing a GitHub related OSINT challenge I check the commits: We have lots, but Update flag.txt is the important one now.
category: osint
triggers: [gus, general, unknown]
tools: []
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-nahamcon-2021-writeups-8cef99c5dcb4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Gus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-nahamcon-2021-writeups-8cef99c5dcb4.json` (`TECH-2B3132ED7B2A78C4`)
**Source validation:** `imported`

## When to use

- Gus
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: This is Stage 1 of Path 4 in The Mission. After solving this challenge, you may need to refresh the page to see the newly unlocked challenges. Use open-source intelligence to track down information on Gus. With the flag of this challenge, you should also find details you can use in later challenges.

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: # NOTE: # This flag submits for the `Gus` challenge you should see after solving `Meet The Team`, after you solve `Bionic` <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
