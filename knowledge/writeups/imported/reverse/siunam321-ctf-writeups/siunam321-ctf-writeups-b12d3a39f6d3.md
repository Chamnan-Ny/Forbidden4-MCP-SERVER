# Ready Gladiator 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF39BDCF9A3021B9`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Ready Gladiator 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, file, john

## Phases

### flag_recovery: Find the flag

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1)-[2023.03.28|22:54:49(HKT)]
└> nc saturn.picoctf.net 62467
Submit your warrior: (enter 'end' when done)
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```asm
;redcode
;name Imp Ex
;assert 1
mov 0, 1
end
```

### flag_recovery: Find the flag (command 3)

In this challenge, we can nc to the instance machine: In here, we can submit our warrior. In this challenge, we can also download a file called imp.red: Hmm... First off, what is "CoreWars"? According to Core Wars documentation: Core Wars is a _programming game_ in which two or more programs run in a simulated computer with the goal of terminating every other program and surviving as long as possible. Known as _Warriors_, these programs are are written in an assembly language called _Redcode_. A

```asm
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

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Reverse-Engineering/Ready-Gladiator-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
