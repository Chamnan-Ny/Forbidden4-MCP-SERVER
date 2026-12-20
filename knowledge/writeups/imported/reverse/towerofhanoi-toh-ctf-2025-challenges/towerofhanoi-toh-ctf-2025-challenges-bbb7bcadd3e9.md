# rev provolang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E55DC7B432FD9C95`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: rev/rev-provolang/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-provolang/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

Who said provolas do not make for a great programming language? No one, actually

## Concept

Who said provolas do not make for a great programming language? No one, actually

## Objective

Reproduce the documented solution for rev provolang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Walkthrough
- Walkthrough (command 2)
- Walkthrough (command 3)

## Tools

python, strings, file

## Phases

### exploitation: Walkthrough

We can run file provolang to inspect it: It is a stripped ELF binary, but from strings we can see the following: Cross-referencing the strings with the contents of chall.prvl, we can probably deduce that provolang is a case-sensitive language where each instruction/opcode is a variation of the word "provola" with different capitalizations, and possibly some leetcode substitutions. Given that the interpreter is stripped, a good approach to reverse-engineer how it works is to perform dynamic analy

```bash
➜  chall file provolang
provolang: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=cbc4433fe48108ebae014e3c3886a6edd5ac2d48, for GNU/Linux 3.2.0, stripped
```

**Expected:** -➜  chall strings provolang
[...]
__gmon_start__
PROVOLA Interpreter v1.0
Usage: %s 
provola
PRovOLA
PrOVOLA
ProVOLA
provOLa
prOvOLA
pr0VoLA
pROVOLA
prOVOLA
proVOLA
provOLA
provoLA
pRoVOLA
prOVOla
;*3$"
GCC: (GNU) 14.2.1 20250110 (Red Hat 14.2.1-7)
[...]

### exploitation: Walkthrough (command 2)

We can run file provolang to inspect it: It is a stripped ELF binary, but from strings we can see the following: Cross-referencing the strings with the contents of chall.prvl, we can probably deduce that provolang is a case-sensitive language where each instruction/opcode is a variation of the word "provola" with different capitalizations, and possibly some leetcode substitutions. Given that the interpreter is stripped, a good approach to reverse-engineer how it works is to perform dynamic analy

Documented artifact:
pRovola prOVOla Provola 0 provola pRovola provoLA pRoVOLA pRovola 116 1 provola Provola provola Provola pRovola provola pRovola "PRovola" provola pr0VoLA provola Provola 0 provola Provola provola
pRovola prOVOla Provola 1 provola pRovola provoLA pRoVOLA pRovola 111 1 provola Provola provola Provola pRovola provola pRovola "PRovola" provola pr0VoLA provola Provola 0 provola Provola provola
pRovola prOVOla Provola 2 provola pRovola provoLA pRoVOLA pRovola 104 1 provola Provola provola Provola pRovola provola pRovola "PRovola" provola pr0VoLA provola Provola 0 provola Provola provola
pRovola prOVOla Provola 3 provola pRovola provoLA pRoVOLA pRovola 123 1 provola Provola provola Provola pRovola provola pRovola "PRovola" provola pr0VoLA provola Provola 0 provola Provola provola
pRovola prOVOla Provola 36 provola pRovola provoLA pRoVOLA pRovola 125 1 provola Provola provola Provola pRovola provola pRovola "PRovola" provola pr0VoLA provola Provola 0 provola Provola prov

**Expected:** -➜  chall strings provolang
[...]
__gmon_start__
PROVOLA Interpreter v1.0
Usage: %s 
provola
PRovOLA
PrOVOLA
ProVOLA
provOLa
prOvOLA
pr0VoLA
pROVOLA
prOVOLA
proVOLA
provOLA
provoLA
pRoVOLA
prOVOla
;*3$"
GCC: (GNU) 14.2.1 20250110 (Red Hat 14.2.1-7)
[...]

### exploitation: Walkthrough (command 3)

We can run file provolang to inspect it: It is a stripped ELF binary, but from strings we can see the following: Cross-referencing the strings with the contents of chall.prvl, we can probably deduce that provolang is a case-sensitive language where each instruction/opcode is a variation of the word "provola" with different capitalizations, and possibly some leetcode substitutions. Given that the interpreter is stripped, a good approach to reverse-engineer how it works is to perform dynamic analy

Documented artifact:
reg0 469681607912613 ; reg0 ; 
reg0 "printer" ; call ; 
reg0 2266930679295194654 ; reg0 ; 
reg0 "printer" ; call ; 
reg1 "" ; reg0 1 ; syscall ; 
reg0 "read_flag" ; call ; 
reg1 0 ; reg1 ; reg0 0 ; reg0 ; 
reg0 ; reg0 "cut_newline" ; call ; 
reg1 0 ; reg1 ; 
reg0 719952190591175592 ; reg0 ; 
reg0 "printer" ; call ; 
reg0 100013585934 ; reg0 ; 
reg0 "printer" ; call ; 
reg0 1 ; syscall ; 
reg3 reg1 ; reg0 1 ; reg1 10 ; reg2 1 ; syscall ; 
reg0 5674673370347023 ; reg0 ; 
reg0 "printer" ; call ; 
reg0 31505361438 ; reg0 ; 
reg0 "printer" ; call ; 
reg0 1 ; reg1 46 ; reg2 1 ; syscall ; syscall ; syscall ; 
reg1 32 ; syscall ; 
reg3 ; 
reg0 "check" ; call ; 
reg0 0 ; reg0 ; reg0 - reg0 1 ; 
reg1 "wrong flag" ; jp ; 
reg0 "correct flag" ; jmp ; 

reg0 "get_char" ; label ; 
reg0 ; reg1 "_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 _:{}?" ; reg0 @ reg1 reg0 ; reg0 ; 
ret ; 

reg0 "printer" ; label ; 
reg6 69 ; 
reg3 ; reg0 - reg3 * / reg3 reg6 reg6 ; r

**Expected:** -➜  chall strings provolang
[...]
__gmon_start__
PROVOLA Interpreter v1.0
Usage: %s 
provola
PRovOLA
PrOVOLA
ProVOLA
provOLa
prOvOLA
pr0VoLA
pROVOLA
prOVOLA
proVOLA
provOLA
provoLA
pRoVOLA
prOVOla
;*3$"
GCC: (GNU) 14.2.1 20250110 (Red Hat 14.2.1-7)
[...]

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `rev/rev-provolang/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-provolang/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
