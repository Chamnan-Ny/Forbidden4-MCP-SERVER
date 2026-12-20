---
id: challenge-imported-html-58bbca
name: Imported HTML (01a7c1)
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS using web messages and JSON.parse! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [imported html, xss, unknown, imported, html]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f52e2ce5330e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f52e2ce5330e.json` (`TECH-1A9E272F540AD2F2`)
**Source validation:** `imported`

## When to use

- Imported HTML
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: In this web message, it has an event listener that listening for a web message. Then, it'll parse the message as JSON data via JSON.parse. Moreover, the event listener doesn't verify the origin of incoming messages correctly. Also, in the switch statement, it has a case called load-channel. What that case do is to change an

### 2. Exploitation (command 2)

Home page: View source page: In this web message, it has an event listener that listening for a web message. Then, it'll parse the message as JSON data via JSON.parse. Moreover, the event listener doesn't verify the origin of incoming messages correctly. Also, in the switch statement, it has a case called load-channel. What that case do is to change an Documented artifact: Then host it on the exploit server, and deliver it to victim: # What we've learned: 1. DOM XSS using web messages and `JSON.parse`

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
