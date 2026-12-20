---
id: challenge-armssembly-1-e86b16
name: ARMssembly 1
description: Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.
category: reverse
triggers: [armssembly 1, general, unknown, armssembly]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-f5664f1f1d85
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ARMssembly 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-f5664f1f1d85.json` (`TECH-E5F621B8BA24118A`)
**Source validation:** `imported`

## When to use

- ARMssembly 1
- general
- Unknown

## Steps

### 1. Going through the functions

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it. Documented artifact: func: sub sp, sp, #32 str w0, [sp, 12] mov w0, 68 str w0, [sp, 16] mov w0, 2 str w0, [sp, 20] mov w0, 3 str w0, [sp, 24] ldr w0, [sp, 20] ldr w1, [sp, 16] lsl w0, w1, w0 str w0, [sp, 28] ldr w1, [sp, 28] ldr w0, [sp, 24] sdiv w0, w1, w0 str w0, [sp, 28] ldr w1, [sp, 28] ldr w0, [sp, 12] sub w0, w1, w0 str w0, [sp, 28] ldr w0, [sp, 28] add sp, sp, 32 ret .size func, .-func .section .rodata .align 3

**Expected:** mov w0, 68 ... lsl x,y,z ... sdiv x,y,z

### 2. Going through the functions (command 2)

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it. Documented artifact: sub sp, sp, #32 str w0, [sp, 12] mov w0, 68 str w0, [sp, 16] mov w0, 2 str w0, [sp, 20] mov w0, 3 str w0, [sp, 24]

**Expected:** mov w0, 68 ... lsl x,y,z ... sdiv x,y,z

### 3. Going through the functions (command 3)

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it. Documented artifact: stack + 12 = user input stack + 16 = 68 stack + 20 = 2 stack + 24 = 3

**Expected:** mov w0, 68 ... lsl x,y,z ... sdiv x,y,z

### 4. Solving

So what is the important part? Where does our input come into play? Documented artifact: <REDACTED_FLAG>

**Expected:** sub w0, w1, w0

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
