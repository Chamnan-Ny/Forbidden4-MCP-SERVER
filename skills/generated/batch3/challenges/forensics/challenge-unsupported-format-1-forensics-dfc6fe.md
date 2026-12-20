---
id: challenge-unsupported-format-1-forensics-dfc6fe
name: Unsupported Format 1, (forensics)
description: My friend sent me a picture of his brand new computer, but something strange happened to it and now it says "Unsupported Format" when I try to open it. Can you try to help me recover the image?
category: forensics
triggers: [unsupported format 1 forensics, general, 2023 patriot ctf, unsupported, format, forensics]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-f8fe08d5fe33
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Unsupported Format 1, (forensics)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-f8fe08d5fe33.json` (`TECH-8FE647B8BE114E4A`)
**Source validation:** `imported`

## When to use

- Unsupported Format 1, (forensics)
- general
- 2023 Patriot CTF

## Steps

### 1. Solution

The jpeg file does not open. Use a hex editor (I use HxD to open the file. You can see an area that says CORRUPTED over and over. Remove everything with CORRUPTED and save the file. You are now able to open the image and get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
