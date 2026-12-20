---
id: challenge-reverse-engineering-10fd65
name: Reverse Engineering
description: Static Analysis: take the app, unpack it, check what's inside (don't run it). Dynamic Analysis: get to know what's going on at run-time by running the app. Dynamic Analysis Techniques 1. Debugging 2. Instrumentation
category: misc
triggers: [reverse engineering, general, unknown, reverse, engineering]
tools: [strings, openssl, frida]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-d3518d59b46e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reverse Engineering

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-d3518d59b46e.json` (`TECH-4BD9D0088387CEDE`)
**Source validation:** `imported`

## When to use

- Reverse Engineering
- general
- Unknown

## Steps

### 1. Usual workflow

Key: learn when to switch between static and dynamic analysis Documented artifact: +-------------------------------------------+ | v +------------+--------------+ +-----------------------------+ | | | | | Static Analysis | | Dynamic Analysis | | | | | +---------------------------+ +---------------+-------------+ ^ | | | +-------------------------------------------+

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
