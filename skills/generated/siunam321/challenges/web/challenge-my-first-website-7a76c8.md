---
id: challenge-my-first-website-7a76c8
name: My First Website :)
description: Welcome to my another writeup! In this picoGym challenge, you'll learn: Inspecting HTML! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [my first website, general, unknown, first, website]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f94e238f42fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# My First Website :)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f94e238f42fb.json` (`TECH-6C6FE3B2165F4730`)
**Source validation:** `imported`

## When to use

- My First Website :)
- general
- Unknown

## Steps

### 1. Enumeration

Home page: Pretty empty. Let's view source page: In here, we found the first 3 parts of the flag: <REDACTED_FLAG>'s part 2/3 of the flag: t3ct1ve_0r_ju5t */ myjs.js: js [...] window.onload = function() { openTab('tabintro', this, '#222'); } /* Javascript sure is neat.

**Expected:** [...] My First Website :) [...] Html is neat. Anyways have 1/3 of the flag: <REDACTED_FLAG> [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
