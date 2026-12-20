---
id: challenge-index-388b4f
name: index (2bb8d6)
description: Search the image information using search engines. Google Images
category: pwn
triggers: [index, mitigations, unknown]
tools: [wget, strings, file, binwalk, exiftool, steghide, zsteg, john, pdfinfo]
artifacts: [.txt, .jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-f5d113028c7e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-f5d113028c7e.json` (`TECH-21689A9C3C719161`)
**Source validation:** `imported`

## When to use

- index
- mitigations
- Unknown

## Steps

### 1. Outguess

Outguess is a steganography tool for JPG, PPM and PNM.

```bash
outguess -k "passphrase" -d hidden.txt example.jpg out.jpg
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
