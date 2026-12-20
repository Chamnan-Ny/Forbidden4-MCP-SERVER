---
id: challenge-source-code-disclosure-via-backup-files-ed2fc0
name: Source code disclosure via backup files
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [source code disclosure via backup files, general, unknown, source, code, disclosure, backup, files]
tools: [curl, wget, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a62e2b86173e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Source code disclosure via backup files

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a62e2b86173e.json` (`TECH-EB7159ADC0B5C1B2`)
**Source validation:** `imported`

## When to use

- Source code disclosure via backup files
- general
- Unknown

## Steps

### 1. Exploitation

Home page: In robots.txt, I found something interesting: robots.txt is a plaintext file that let robots(crawlers) know which page shouldn't be indexed. Let's go there: Found a backup file! ProductTemplate.java.bak. We can download it via wget: This random string looks like the password for the PostgresSQL database! Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-3] └─# curl https://0a130056031f083bc036cc3700250088.web-security-academy.net/robots.txt User-agent: * Disallow: /backup

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-3] └─# wget https://0a130056031f083bc036cc3700250088.web-security-academy.net/backup/ProductTemplate.java.bak

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
