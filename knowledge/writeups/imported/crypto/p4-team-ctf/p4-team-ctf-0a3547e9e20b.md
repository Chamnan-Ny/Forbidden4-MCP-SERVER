# re 150 serial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-054300687BE6B4A3`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/re_150_serial/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_150_serial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

Run and capture the flag! Download serial ENG PL We were given a binary, asking for a serial and telling us whether it's correct. Disassembling it gave a weird result - for example: still working just fine. Stepping through the code we can see a number of checks being done on our input. I decided to set registers manually to expected values whenever there was a cmp validating our input, which allowed me to do the task in a single run. The checks were pretty basic - for example: After collecting all the checks like this one, we manually calculated every character. Typing it into the binary confirms it's correct, so we submitted it as a flag. PL version Dostaliśmy binarkę proszącą o podanie ha

## Concept

Run and capture the flag! Download serial ENG PL We were given a binary, asking for a serial and telling us whether it's correct. Disassembling it gave a weird result - for example: still working just fine. Stepping through the code we can see a number of checks being done on our input. I decided to set registers manually to expected values whenever there was a cmp validating our input, which allowed me to do the task in a single run. The checks were pretty basic - for example: After collecting all the checks like this one, we manually calculated every character. Typing it into the binary confirms it's correct, so we submitted it as a flag. PL version Dostaliśmy binarkę proszącą o podanie ha

## Objective

Reproduce the documented solution for re 150 serial and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Serial (Reverse, 150p)
- Serial (Reverse, 150p) (command 2)
- Serial (Reverse, 150p) (command 3)

## Phases

### analysis: Serial (Reverse, 150p)

Run and capture the flag! Download serial ENG PL We were given a binary, asking for a serial and telling us whether it's correct. Disassembling it gave a weird result - for example: still working just fine. Stepping through the code we can see a number of checks being done on our input. I decided to set registers manually to expected values whenever there was a cmp validating our input, which allowed me to do the task in a single run. The checks were pretty basic - for example: After collecting

Documented artifact:
0x00400a2c      je 0x400a3c
0x00400a2e      mov ax, 0x5eb
0x00400a32      xor eax, eax
0x00400a34      je 0x400a30
0x00400a36      call 0x424a24
0x00400a3b      add byte [rdi], cl
0x00400a3d      mov dh, 0x85

### analysis: Serial (Reverse, 150p) (command 2)

Run and capture the flag! Download serial ENG PL We were given a binary, asking for a serial and telling us whether it's correct. Disassembling it gave a weird result - for example: still working just fine. Stepping through the code we can see a number of checks being done on our input. I decided to set registers manually to expected values whenever there was a cmp validating our input, which allowed me to do the task in a single run. The checks were pretty basic - for example: After collecting

Documented artifact:
movzx eax, byte [rbp - 0x1ff]
movsx edx, al
movzx eax, byte [rbp - 0x1f2]
movsx eax, al
add eax, edx
cmp eax, 0x9b

### analysis: Serial (Reverse, 150p) (command 3)

Run and capture the flag! Download serial ENG PL We were given a binary, asking for a serial and telling us whether it's correct. Disassembling it gave a weird result - for example: still working just fine. Stepping through the code we can see a number of checks being done on our input. I decided to set registers manually to expected values whenever there was a cmp validating our input, which allowed me to do the task in a single run. The checks were pretty basic - for example: After collecting

Documented artifact:
0x00400a2c      je 0x400a3c
0x00400a2e      mov ax, 0x5eb
0x00400a32      xor eax, eax
0x00400a34      je 0x400a30
0x00400a36      call 0x424a24
0x00400a3b      add byte [rdi], cl
0x00400a3d      mov dh, 0x85

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/re_150_serial/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/re_150_serial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
