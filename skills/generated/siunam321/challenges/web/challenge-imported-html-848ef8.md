---
id: challenge-imported-html-848ef8
name: Imported HTML (363d34)
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in jQuery selector sink using a hashchange event! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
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
source_playbook: siunam321-ctf-writeups-2b4097917e4b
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

**Source:** `siunam321-ctf-writeups-2b4097917e4b.json` (`TECH-010042DB214951A5`)
**Source validation:** `imported`

## When to use

- Imported HTML
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: View source page: In here, we can see that it uses jQuery's $() selector function to auto-scroll to a given post, whose title is passed via the location.hash property. Now, since the location.hash is controlled by the user, we can try to exploit that. To do so, we need to trigger the hashchange event handler without user interaction. For example, we can use an

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
