---
id: challenge-32-bit-arm-assembly-26de20
name: 32 bit arm assembly
description: R0 GPR (General Purpose Register) R1 GPR (General Purpose Register) R2 GPR (General Purpose Register) ... R11 GPR (General Purpose Register) R12 GPR (General Purpose Register) R13 Stack Pointer R14 Link Register R15 Program Counter - Is responsible for directing the CPU to what instruction will be executed next. Control the PC directly (not recommended in User mode.) mov r15, 0x00000000 CPSR (Current Program Status Register) - Stores information about the program and the results of a particular operation.
category: pwn
triggers: [32 bit arm assembly, general, unknown, bit, arm, assembly]
tools: [radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-b2f39c3e11e6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 32 bit arm assembly

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-b2f39c3e11e6.json` (`TECH-DE644513C030E95F`)
**Source validation:** `imported`

## When to use

- 32 bit arm assembly
- general
- Unknown

## Steps

### 1. Create Assembly Program

To compile it, run the following commands. Documented artifact: @ LR Demo - Link Register Demo .global __start __start: mov r7, #0x30 @ mov hex 30 into r7 b no_return @ branch to no_return function which never returns no_return: mov r7, #1 @ mov decimal 1 into r7 bl my_function @ go to my_function which after execution wrap_up: mov r7, #0x12 @ mov hex 12 into r7 b exit @ branch to exit my_function: mov r0, #10 @ mov decimal 10 into r0 mov pc, lr @ mov the ret address into the program counter exit: mov r7, #1 @ sys_exit svc 0

### 2. Create Assembly Program (command 2)

To compile it, run the following commands.

```bash
as -o sample.o sample.s
ld -o sample sample.o
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
