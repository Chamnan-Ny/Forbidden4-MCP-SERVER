# train arms

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4848F51656367435`
> Repository: ByteBandits/writeups
> Original path: b01lers-ctf-2020/reverse/train_arms/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/reverse/train_arms/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** B 01 Lers CTF 2020
**Difficulty:** 

## Description

Public b 01 lers ctf 2020 write-up for train arms.

## Concept

Reproduce the documented solution for train arms and recover the flag.

## Objective

Reproduce the documented solution for train arms and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```asm
.cpu cortex-m0
.thumb
.syntax unified
.fpu softvfp

.data 
    flag: .string "REDACTED" //len = 28

.text
.global main
main:
    ldr r0,=flag
    eors r1,r1
    eors r2,r2
    movs r7,#1
    movs r6,#42
loop:
    ldrb r2,[r0,r1]
    cmp r2,#0
    beq exit
    lsls r3,r1,#0
    ands r3,r7
    cmp r3,#0
    bne f1//if odd
    strb r2,[r0,r1]
    adds r1,#1
    b loop
f1:
    eors r2,r6
    strb r2,[r0,r1]
    adds r1,#1
    b loop

exit:
    wfi
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python solve.py
b'\x00'
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `b01lers-ctf-2020/reverse/train_arms/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/b01lers-ctf-2020/reverse/train_arms/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
