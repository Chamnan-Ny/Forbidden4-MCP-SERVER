---
id: challenge-file-path-traversal-validation-of-start-of-path-0506b6
name: File path traversal, validation of start of path
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, validation of file extension with null byte bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [file path traversal validation of start of path, path_traversal, unknown, file, path, traversal, validation, start]
tools: [file]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-890dda419823
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# File path traversal, validation of start of path

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-890dda419823.json` (`TECH-8428E2E2D3DD9109`)
**Source validation:** `imported`

## When to use

- File path traversal, validation of start of path
- path_traversal
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that there is a file path trvaersal vulnerability in the display of product images: Also, in the lab background, it said: The application transmits the full file path via a request parameter, and validates that the supplied path starts with the expected folder. To bypass that, we must go back to the / root file system:

```bash
/image?filename=/var/www/images/../../../etc/passwd
```

### 2. Exploitation

Home page: In the previous labs, we found that there is a file path traversal vulnerability in the display of product images: Also, in the lab background, it said: The application validates that the supplied filename ends with the expected file extension. To bypass that, we can use a null byte(%00) to remove the file extension:

```bash
/image?filename=../../../etc/passwd%00.png
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
