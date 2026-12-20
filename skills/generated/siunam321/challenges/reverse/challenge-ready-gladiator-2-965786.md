---
id: challenge-ready-gladiator-2-965786
name: Ready Gladiator 2
description: Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: reverse
triggers: [ready gladiator 2, general, picoctf, ready, gladiator]
tools: [netcat, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7cbd0fba33cd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ready Gladiator 2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7cbd0fba33cd.json` (`TECH-7EAD7B3345DB6735`)
**Source validation:** `imported`

## When to use

- Ready Gladiator 2
- general
- picoCTF

## Steps

### 1. Find the flag

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:12:01(HKT)]
└> cat imp.red
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:12:13(HKT)]
└> nc saturn.picoctf.net 56794 < imp.red
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
Submit your warrior: (enter 'end' when done)

Warrior1:
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end

Rounds: 100
Warrior 1 wins: 0
Warrior 2 wins: 0
Ties: 100
Try again. Your warrior (warrior 1) must win 100 times.
```

### 2. Find the flag (command 2)

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```bash
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end
```

### 3. Find the flag (command 3)

In this challenge, we can download a file and able to connect the instance machine via nc: In the previous challenge (Ready Gladiator 1), we've learned what is CoreWars and how it works. In "Redcode" assembly language, there's a JMP instruction, which jumps to a value. Hmm... What if we control the target address of the "Imp" opponent MOV instruction after it has been copied over? That being said, can we use the JMP instruction to jump back behind so that "Imp" can't move forward, which will the

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-2)-[2023.03.28|23:13:24(HKT)]
└> nc saturn.picoctf.net 56794 < imp.red
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end
Submit your warrior: (enter 'end' when done)

Warrior1:
;redcode
;name Imp Ex
;assert 1
jmp 0,<-2
end

Rounds: 100
Warrior 1 wins: 100
Warrior 2 wins: 0
Ties: 0
You did it!
<REDACTED_FLAG>
```

## Placeholders to review

`HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
