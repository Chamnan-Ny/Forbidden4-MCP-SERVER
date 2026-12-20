---
id: challenge-imint-and-geoint-ff989d
name: imint and geoint
description: Search the keyword which is found in the image. Name Location (country, city, etc.) When does it open
category: pwn
triggers: [imint and geoint, general, unknown, imint, geoint]
tools: [file, exiftool]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-1ba5793b644c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# imint and geoint

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-1ba5793b644c.json` (`TECH-83B43A5F8AD5CD0A`)
**Source validation:** `imported`

## When to use

- imint and geoint
- general
- Unknown

## Steps

### 1. Video (mp4) Geolocation

FFmpeg extracts every single frame from a video.

```bash
# -i: input file
# %06d: followed by six digits e.g. img_000001.png, img_000002.png, etc.
# -hide_banner: hide unnecessary text.
# -r: frame rate (e.g. 1 frame per second)
ffmpeg -i example.mp4 -r 1 img_%06d.png -hide_banner
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
