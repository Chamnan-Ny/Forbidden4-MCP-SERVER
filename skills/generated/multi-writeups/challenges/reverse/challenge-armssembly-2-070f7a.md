---
id: challenge-armssembly-2-070f7a
name: ARMssembly 2
description: If you've read my previous ARMssembly writeups, you know the drill. It's time to delv deep into the functions.
category: reverse
triggers: [armssembly 2, general, unknown, armssembly]
tools: [file, radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-f07a7a0c5659
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ARMssembly 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-f07a7a0c5659.json` (`TECH-9D16877E026A0631`)
**Source validation:** `imported`

## When to use

- ARMssembly 2
- general
- Unknown

## Steps

### 1. Function analysis

If you've read my previous ARMssembly writeups, you know the drill. It's time to delv deep into the functions. Documented artifact: func1: sub sp, sp, #32 str w0, [sp, 12] str wzr, [sp, 24] str wzr, [sp, 28] b .L2 .L3: +-->ldr w0, [sp, 24] | add w0, w0, 3 | str w0, [sp, 24] | ldr w0, [sp, 28] | add w0, w0, 1 | str w0, [sp, 28] .L2: | ldr w1, [sp, 28] | ldr w0, [sp, 12] | cmp w1, w0 +---bcc .L3 ldr w0, [sp, 24] add sp, sp, 32 ret .size func1, .-func1 .section .rodata .align 3

### 2. Solving it

So what do we actually need to do? Well think about it... we just want to loop. But can we do this without looping? 2403814618 loops is quite a lot.... How about we just calculate 2403814618 * 3, since we know that 3 will be added everytime and this is what will be printed. What is the result? 7211443854 Great! Just turn into hex and... Well not so fast. It needs to be a 32bit number, here's how we convert:

```python
>>> result = int(hex(7211443854),16) & 0xffffffff
>>> f'{result:08x}'
'add5e68e'
>>>
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
