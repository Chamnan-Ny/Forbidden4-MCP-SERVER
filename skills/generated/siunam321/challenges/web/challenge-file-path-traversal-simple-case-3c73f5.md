---
id: challenge-file-path-traversal-simple-case-3c73f5
name: File path traversal, simple case
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, simple case! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [file path traversal simple case, path_traversal, unknown, file, path, traversal, simple, case]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-17e0f6961865
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# File path traversal, simple case

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-17e0f6961865.json` (`TECH-B528200DA964E094`)
**Source validation:** `imported`

## When to use

- File path traversal, simple case
- path_traversal
- Unknown

## Steps

### 1. Exploitation

Home page: View-source: As you can see, the img tag's attribute src is using a GET parameter called filename. This might be vulnerable to path traversal! Let's open one of those product images: Hmm... What if I can use the ../ to move up a directory level and try to retrieve /etc/passwd file? To do so, I'll intercept the request via Burp Suite: When we move up 1 directory level, it outputs No such file. Let's move up more directory levels until we retrieved the /etc/passwd file! When we move up

**Expected:** The Lazy Dog $81.33 View details All-in-One Typewriter $50.04 View details [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
