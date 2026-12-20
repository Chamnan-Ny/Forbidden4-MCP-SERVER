---
id: challenge-armssembly-0-da636b
name: ARMssembly 0
description: I would say that I am somewhat comfortable with classic x86 assembly, but I had to learn about ARM for this challenge (which I love! Learning new stuff is more than cool). So we can break down the first function, step by step:
category: reverse
triggers: [armssembly 0, general, unknown, armssembly]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-2c6eb5a6d0d4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ARMssembly 0

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-2c6eb5a6d0d4.json` (`TECH-A7DCD5691A5DBA91`)
**Source validation:** `imported`

## When to use

- ARMssembly 0
- general
- Unknown

## Steps

### 1. Understanding the basics

I would say that I am somewhat comfortable with classic x86 assembly, but I had to learn about ARM for this challenge (which I love! Learning new stuff is more than cool). So we can break down the first function, step by step: Documented artifact: func1: sub sp, sp, #16 str w0, [sp, 12] str w1, [sp, 8] ldr w1, [sp, 12] ldr w0, [sp, 8] cmp w1, w0 bls .L2 ldr w0, [sp, 12] b .L3

**Expected:** sub x,y, #z ... str w0, [sp, 12] str w1, [sp, 8] ... ldr w1, [sp, 12] ldr w0, [sp, 8] ... cmp w1, w0 ... bls .L2

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
