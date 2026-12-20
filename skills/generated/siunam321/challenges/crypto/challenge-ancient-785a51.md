---
id: challenge-ancient-785a51
name: Ancient
description: Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: crypto
triggers: [ancient, general, unknown]
tools: [python, strings, file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-1a77db15f545
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ancient

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1a77db15f545.json` (`TECH-C3E7FA59385268AB`)
**Source validation:** `imported`

## When to use

- Ancient
- general
- Unknown

## Steps

### 1. Find the flag

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:00:30(HKT)]
└> file challenge.png
challenge.png: data
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)] └> strings challenge.png IHDR iCCPICC profile [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:03:26(HKT)]
└> xxd challenge.png | head -n 1
00000000: 0000 0000 aa0a 1a0a 0000 000d 4948 4452  ............IHDR
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)] └> strings challenge.png IHDR iCCPICC profile [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: Which should be a png image file. However, when we open it: It said it's broken! Let's use strings to view all the strings! iCCPICC profile??* Let's google that: Right off the bat, we found another CTF's writeup: Wikipedia's magic headers: So, the challenge.png is missing the PNG's magic header? In our case, it's missing the first 6 bytes: 89 50 4E 47 0D 0A. To fix that image, we can use hexeditor to modify the raw bytes: It's an image now! challenge.pn

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:05:08(HKT)]
└> file challenge.png
challenge.png: PNG image data, 400 x 170, 8-bit/color RGBA, non-interlaced
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Crypto/Ancient)-[2023.02.17|23:01:38(HKT)] └> strings challenge.png IHDR iCCPICC profile [...]

## Placeholders to review

`HKT`, `IHDR`, `RGBA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
