---
id: challenge-file-path-traversal-traversal-sequences-stripped-with-superfluous-url-decode-f10948
name: File path traversal, traversal sequences stripped with superfluous URL-decode
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences stripped with superfluous URL-decode! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [file path traversal traversal sequences stripped with superf, path_traversal, unknown, file, path, traversal, sequences, stripped, superfluous, url-decode]
tools: [file, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-90ea82333771
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# File path traversal, traversal sequences stripped with superfluous URL-decode

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-90ea82333771.json` (`TECH-298F430115252AD5`)
**Source validation:** `imported`

## When to use

- File path traversal, traversal sequences stripped with superfluous URL-decode
- path_traversal
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that there is a file path traversal vulnerability in the display of product images: Also, in the lab background, it said: The application blocks input containing path traversal sequences. It then performs a URL-decode of the input before using it. To bypass that, we can use double URL encoding: To do so, I'll use CyberChef to do URL encoding: Now, we can use %252E%252E%252F as ../: Documented artifact: # Before URL encoded /image?filename=../../../etc/passwd # After double URL encoded /image?filename=%252E%252E%252F%252E%252E%252F%252E%252E%252F/etc/passwd

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
