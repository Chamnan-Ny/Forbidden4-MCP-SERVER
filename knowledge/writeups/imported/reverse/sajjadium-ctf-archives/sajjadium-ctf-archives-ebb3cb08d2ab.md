# Language Spec v2 for ICICLE (Imaginary Ctf Instruction Collection for Learning assEmbly)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C67966629D21E309`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/ImaginaryCTF/2021/rev/An_ICICLE_to_Remember/spec_v2.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ImaginaryCTF/2021/rev/An_ICICLE_to_Remember/spec_v2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Each line contains an instruction, label, or comment. Instructions should be formatted like the following: add r1, r2, 5 That is, there should be a single space after the command name, and then arguments should be separated by a comma and a space. Arguments can be a int, string, register, or dereferenced memory location. A label is a string, followed by a ":", like the following: Comments are any line that begin with a #, and these are skipped. Additionally, you can place a comment after an instruction, to similarly no effect. Whitespace at the beginning/end of lines is ignored.

## Concept

Each line contains an instruction, label, or comment. Instructions should be formatted like the following: add r1, r2, 5 That is, there should be a single space after the command name, and then arguments should be separated by a comma and a space. Arguments can be a int, string, register, or dereferenced memory location. A label is a string, followed by a ":", like the following: Comments are any line that begin with a #, and these are skipped. Additionally, you can place a comment after an instruction, to similarly no effect. Whitespace at the beginning/end of lines is ignored.

## Objective

Reproduce the documented solution for Language Spec v2 for ICICLE (Imaginary Ctf Instruction Collection for Learning assEmbly) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writing Code in ICICLE
- Instructions
- j
- jnz

## Tools

strings, radare2, file

## Phases

### analysis: Writing Code in ICICLE

Each line contains an instruction, label, or comment. Instructions should be formatted like the following: add r1, r2, 5 That is, there should be a single space after the command name, and then arguments should be separated by a comma and a space. Arguments can be a int, string, register, or dereferenced memory location. A label is a string, followed by a ":", like the following: Comments are any line that begin with a #, and these are skipped. Additionally, you can place a comment after an inst

**Expected:** main:

### analysis: Instructions

A complete list of instructions can be found below:

Documented artifact:
Arithmetic:
add
sub
mult
div
mod
xor
and
or
rev
mov

Type Conversion:
strint
intstr

I/O:
pr
readstr
readint

Control Flow (new!):
j
jnz
jz
jl

### analysis: j

Takes one argument, the name of a label. Immediately jumps to the label. For example, the following code will loop infinitely.

**Expected:** main:

j main

### analysis: jnz

Takes two args, a value and the name of a label. If a0 is not zero, jump to the label. For example, the following code will loop 10 times.

Documented artifact:
mov r1, 10
loop:
sub r1, r1, 1
jnz loop

### analysis: jz

Takes two args, a value and the name of a label. If a0 is zero, jump to the label. For example, the following code will loop 10 times.

Documented artifact:
mov r1, 10
loop:
sub r1, r1, 1
jz end
j loop

end:

### analysis: jl

Takes three args, two values and the name of a label. If a0 is less than a1, jump to the label. For example, the following code will loop 10 times.

Documented artifact:
mov r1, 0
loop:
add r1, r1, 1
jl r1, 10, loop

### analysis: Instructions

A complete list of instructions can be found below:

Documented artifact:
Arithmetic:
add
sub
mult
div
mod
xor
and
or
rev
mov

Type Conversion:
strint
intstr

I/O (some new!):
pr
readstr
readint
readf
writef
exec

Control Flow:
j
jnz
jz
jl

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/ImaginaryCTF/2021/rev/An_ICICLE_to_Remember/spec_v2.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ImaginaryCTF/2021/rev/An_ICICLE_to_Remember/spec_v2.md
- Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ImaginaryCTF/2021/rev/Ay_Yi_Yi/spec_v3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
