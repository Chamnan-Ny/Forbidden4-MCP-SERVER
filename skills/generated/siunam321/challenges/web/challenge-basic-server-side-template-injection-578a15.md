---
id: challenge-basic-server-side-template-injection-578a15
name: Basic server-side template injection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic server-side template injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [basic server-side template injection, command_injection, unknown, basic, server-side, template, injection]
tools: [burpsuite, file, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8e9daf832a7f
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic server-side template injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8e9daf832a7f.json` (`TECH-51C469F23ABED317`)
**Source validation:** `imported`

## When to use

- Basic server-side template injection
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}} ${7*7}

### 2. Exploitation (command 2)

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}} ${7*7}

### 3. Exploitation (command 3)

Home page: First, we need to detect does the SSTI(Server-Side Template Injection) vulnerability exist. To do so, we can fuzz the site via ${{

**Expected:** {{7*7}} ${7*7}

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
