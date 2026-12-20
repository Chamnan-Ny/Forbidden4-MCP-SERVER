# optimisedstrcmp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA06FEDA51A9B604`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: rev/whatsinthebox/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/rev/whatsinthebox/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "just open the box" The file box was provided.

## Concept

Description: "just open the box" The file box was provided.

## Objective

Reproduce the documented solution for optimisedstrcmp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, file, ghidra

## Phases

### analysis: Writeup

box is a 64-bit ELF binary that reads an input and then prints an answer, likely acting as a flag checker. Reversing it with Ghidra shows that the main function reads an input, checks that its length is 46 bytes, then transforms it using simple XOR operations based on a key, and finally compares the result with a global variable. We start by extracting both the key and the global variable val from Ghidra, then reverse the transformation:

```python
val = [
    0x1f, 0x03, 0x14, 0x19, 0x15, 0x96, 0x91, 0x84,
    0xd4, 0xc8, 0x88, 0x12, 0x87, 0x93, 0x85, 0x12,
    0xdc, 0x12, 0x91, 0x9f, 0x80, 0x99, 0x12, 0x9e,
    0xcc, 0x98, 0x12, 0x94, 0x99, 0x80, 0x99, 0x83,
    0x12, 0x93, 0x98, 0x88, 0x12, 0x93, 0x81, 0x12,
    0x94, 0x99, 0xd0, 0x99, 0x83, 0x9a
]
key = 0x56
def reverse_bits(b):
    b = ((b & 0xF0) >> 4) | ((b & 0x0F) > 2) | ((b & 0x33) > 1) | ((b & 0x55) > 3) | (b << 5)) & 0xFF

flag = ""
for v in val:
    x = reverse_bits(v)
    x = ror_3(x)
    c = x ^ key
    flag += chr(c)

print(flag)
```

**Expected:** shows that the main function reads an input, checks that its length is 46 bytes, then transforms it using simple XOR operations based on a key, and finally compares the result with a global variable.

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `rev/whatsinthebox/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/rev/whatsinthebox/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
