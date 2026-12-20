---
id: challenge-ready-gladiator-1-c5a851
name: Ready Gladiator 1
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: reverse
triggers: [ready gladiator 1, binary_patching, picoctf, ready, gladiator]
tools: [netcat, file, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b12d3a39f6d3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ready Gladiator 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b12d3a39f6d3.json` (`TECH-AF39BDCF9A3021B9`)
**Source validation:** `imported`

## When to use

- Ready Gladiator 1
- binary_patching
- picoCTF

## Steps

### 1. Find the flag

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1)-[2023.03.28|22:54:49(HKT)]
└> nc saturn.picoctf.net 62467
Submit your warrior: (enter 'end' when done)
```

### 2. Find the flag (command 2)

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```bash
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
```

### 3. Find the flag (command 3)

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```bash
DAT data
MOV move
ADD add
SUB subtract
MUL multiply
DIV divide
MOD modula (remainder of division)
JMP jump
JMZ jump if zero
JMN jump if not zero
DJN decrement, jump if not zero
SPL split execution
SLT skip if less than
CMP compare (see SEQ)
SEQ skip if equal
SNE skip if not equal
NOP no operation
```

## Placeholders to review

`HKT`, `DAT`, `MOV`, `ADD`, `SUB`, `MUL`, `DIV`, `MOD`, `JMP`, `JMZ`, `JMN`, `DJN`, `SPL`, `SLT`, `CMP`, `SEQ`, `SNE`, `NOP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
