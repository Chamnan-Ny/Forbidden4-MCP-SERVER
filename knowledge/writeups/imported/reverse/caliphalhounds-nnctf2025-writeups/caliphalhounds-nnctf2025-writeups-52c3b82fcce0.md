# Instrucciones para generar reto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BF54047564AA551`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: rev/Dropped_It/gen/README.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/rev/Dropped_It/gen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Instrucciones para generar reto.

## Concept

Public write-up for Instrucciones para generar reto.

## Objective

Reproduce the documented solution for Instrucciones para generar reto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
flag = "<REDACTED_FLAG>"
seg_size = 5 ## Flag length / 6
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
unsigned char flagEnc1[] = { 0x3b, 0x26, 0xea, 0x91, 0xef, };
    unsigned char flagEnc2[] = { 0x2e, 0x31, 0xb9, 0xb0, 0xd6, };
    unsigned char flagEnc3[] = { 0x31, 0x1a, 0xb9, 0x95, 0xd9, };
    unsigned char flagEnc4[] = { 0x66, 0x2c, 0xed, 0xba, 0xfd, };
    unsigned char flagEnc5[] = { 0x3d, 0x79, 0xfa, 0x96, 0xd6, };
    unsigned char flagEnc6[] = { 0xa, 0x69, 0xb8, 0xc4, 0xf4, };
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
gcc -c -O(X nivel del optimización que se desee) flag_func.c
```

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `rev/Dropped_It/gen/README.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/rev/Dropped_It/gen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
