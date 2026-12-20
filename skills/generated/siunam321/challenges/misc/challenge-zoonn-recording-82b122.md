---
id: challenge-zoonn-recording-82b122
name: Zoonn Recording
description: Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆
category: misc
triggers: [zoonn recording, general, hkcert ctf 2022, zoonn, recording]
tools: [file]
artifacts: [.zip, .png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-17e59620937b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Zoonn Recording

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-17e59620937b.json` (`TECH-DF59A1F41EB4EA2D`)
**Source validation:** `imported`

## When to use

- Zoonn Recording
- general
- HKCERT CTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download an attachment: If you look closely, the flag is being reflected on his glass! Let's use ffmeg to flip video horizontally: Now, we can barely see the flag. (Flag format: hkcert22{.*?}) We can also use ffmeg to extract every frames! Now we can view the flag frame by frame: Flag: <REDACTED_FLAG> Documented artifact: ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording] └─# unzip zoonn-recording_010be3c3eae392244bb7390a56118972.zip Archive: zoonn-recording_010be3c3eae392244bb7390a56118972.zip inflating: 2022-02-02 22.22.22 Zzz 22222222222.mp4

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording] └─# ffmpeg -i 2022-02-02\ 22.22.22\ Zzz\ 22222222222.mp4 -vf hflip -c:a copy OUTPUT.mp4

### 2. Find the flag (command 2)

In this challenge, we can download an attachment: If you look closely, the flag is being reflected on his glass! Let's use ffmeg to flip video horizontally: Now, we can barely see the flag. (Flag format: hkcert22{.*?}) We can also use ffmeg to extract every frames! Now we can view the flag frame by frame: Flag: <REDACTED_FLAG> Documented artifact: ┌──(root🌸siunam)-[~/…/HKCERT-CTF-2022/Misc/Zoonn-Recording/output] └─# mkdir output;cd output ┌──(root🌸siunam)-[~/…/HKCERT-CTF-2022/Misc/Zoonn-Recording/output] └─# ffmpeg -i ../output.mp4 '%04d.png'

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording] └─# ffmpeg -i 2022-02-02\ 22.22.22\ Zzz\ 22222222222.mp4 -vf hflip -c:a copy OUTPUT.mp4

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
