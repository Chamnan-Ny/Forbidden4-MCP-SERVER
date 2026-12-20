---
id: challenge-remote-code-execution-via-polyglot-web-shell-upload-2206b8
name: Remote code execution via polyglot web shell upload
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Remote code execution via polyglot web shell upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [remote code execution via polyglot web shell upload, general, unknown, remote, code, execution, polyglot, web, shell, upload]
tools: [file, exiftool]
artifacts: [.jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1f58ad576710
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Remote code execution via polyglot web shell upload

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1f58ad576710.json` (`TECH-74930331606FC1B9`)
**Source validation:** `imported`

## When to use

- Remote code execution via polyglot web shell upload
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In previous labs, we found the image upload function is vulnerable. Let's try to upload a PHP web shell: However, it rejects because our uploaded file is not a valid image. To bypass this, we can upload a polyglot file. Polyglot is a valid form of multiple different file types. Now, we can use exiftool to add "comment", which is the PHP web shell code! Note: The jpg image must be a valid image file. Then, you can use exiftool to verify it: After that, we can uplo

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6] └─# exiftool info exploit.php [...] Comment : [...]

### 2. Exploitation (command 2)

Home page: Login as user wiener: In previous labs, we found the image upload function is vulnerable. Let's try to upload a PHP web shell: However, it rejects because our uploaded file is not a valid image. To bypass this, we can upload a polyglot file. Polyglot is a valid form of multiple different file types. Now, we can use exiftool to add "comment", which is the PHP web shell code! Note: The jpg image must be a valid image file. Then, you can use exiftool to verify it: After that, we can uplo Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6] └─# exiftool -Comment='' exploit.jpg -o exploit.php

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6] └─# exiftool info exploit.php [...] Comment : [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
