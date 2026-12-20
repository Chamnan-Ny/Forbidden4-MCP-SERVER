---
id: challenge-flag79-stego-69-solves-50p-95b7d4
name: flag79, (Stego, 69 solves, 50p)
description: The image is a white square. I did the usual stego tricks (file, exiftool, strings, binwalk) with no success. I opened the image using StegOnline and found a QR code. When you go to the link the flag page appears only for a second then you get spam pages. I contacted the CTF to see if something was wrong with the challenge but they said it was a part of it. I was finally able to get out of the spam pages and see the flag.
category: stego
triggers: [flag79 stego 69 solves 50p, metadata_analysis, 2023 eyes open ctf, flag79, stego, solves]
tools: [strings, file, binwalk, exiftool]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-d6aea42021bd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# flag79, (Stego, 69 solves, 50p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-d6aea42021bd.json` (`TECH-3683E206EF0EF4FB`)
**Source validation:** `imported`

## When to use

- flag79, (Stego, 69 solves, 50p)
- metadata_analysis
- 2023 Eyes Open CTF

## Steps

### 1. Solution

The image is a white square. I did the usual stego tricks (file, exiftool, strings, binwalk) with no success. I opened the image using StegOnline and found a QR code. When you go to the link the flag page appears only for a second then you get spam pages. I contacted the CTF to see if something was wrong with the challenge but they said it was a part of it. I was finally able to get out of the spam pages and see the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
