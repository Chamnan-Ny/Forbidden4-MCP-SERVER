# Architecture

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48EFFCDF16CB6F01`
> Repository: peperunas/pasticciotto
> Original path: IMPLEMENTATION.md
> Source: https://github.com/peperunas/pasticciotto/blob/b1cc0a056ddb63f17d02d7c3f4a61d1e90febb70/IMPLEMENTATION.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Every opcode ending with R uses this addressing mode. E.g:

## Concept

Every opcode ending with R uses this addressing mode. E.g:

## Objective

Reproduce the documented solution for Architecture and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Absolute
- Register direct
- Immediate
- MOVI

## Tools

python

## Phases

### analysis: Absolute

Perform the documented Absolute step.

**Expected:** JMPI 0x200 # jumps to code[0x200]
CALL foo   # jumps to the foo() function

### analysis: Register direct

Every opcode ending with R uses this addressing mode. E.g:

Documented artifact:
MOVR R0, R1 # R0 = R1
MULR R0, R1 # R0 *= R1

### analysis: Immediate

Every opcode ending with I uses this addressing mode. E.g:

Documented artifact:
MOVI R0, 0x2 # R0 = 0x2
MULI R0, 0x2 # R0 *= 0x2

### analysis: MOVI

Perform the documented MOVI step.

**Expected:** Full name: MOVe Immediate to register
Usage: MOVI R0, 0x00
Effect: R0 contains the value 0x00

### analysis: MOVR

Perform the documented MOVR step.

**Expected:** Full name: MOVe Register to register
Usage: MOVR R1, R0
Effect: R0 is copied into R1

### analysis: LODI

Perform the documented LODI step.

**Expected:** Full name: LOaD Immediate offset @ data section to register
Usage: LODI R0, 0x0
Effect: R0 contains data[0x0]

### analysis: LODR

Perform the documented LODR step.

**Expected:** Full name: LOaD offset in Register @ data section to register
Usage: LODR R1, R0
Effect: R1 contains data[R1]

### analysis: STRI

Perform the documented STRI step.

**Expected:** Full name: SToRe @ immediate offset in data section from register
Usage: STRI 0x0, R0
Effect: data[0x0] contains R0

### analysis: STRR

Perform the documented STRR step.

**Expected:** Full name: SToRe @ offset of Register in data section from register
Usage: STRR R1, R0
Effect: data[R1] contains R0

### analysis: ADDI

Perform the documented ADDI step.

**Expected:** Full name: ADD Immediate to register
Usage: ADDI R0, 0x1
Effect: R0 is incremented by 0x1

### analysis: ADDR

Perform the documented ADDR step.

**Expected:** Full name: ADD Register to register
Usage: ADDR R1, R0
Effect: R1 is incremented by R0

### analysis: SUBI

Perform the documented SUBI step.

**Expected:** Full name: SUBstract Immediate from register
Usage: SUBI R0, 0x1
Effect: R0 is decremented by 0x1

## Source

- Repository: `peperunas/pasticciotto`
- Path: `IMPLEMENTATION.md`
- Commit: `b1cc0a056ddb63f17d02d7c3f4a61d1e90febb70`
- URL: https://github.com/peperunas/pasticciotto/blob/b1cc0a056ddb63f17d02d7c3f4a61d1e90febb70/IMPLEMENTATION.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
