# htb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38E7C0584E38F269`
> Repository: hackthebox/university-ctf-2025
> Original path: reversing/Clock Work Memory/htb/solve.py
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Clock%20Work%20Memory/htb/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Python reproduction of the decoding in the C code

## Concept

Python reproduction of the decoding in the C code

## Objective

Use the documented htb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- htb
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Python reproduction of the decoding in the C code

**Expected:** The script's inputs and assumptions match the target.

### exploitation: htb

Run the documented htb script with challenge-specific values.

```python
# Python reproduction of the decoding in the C code

encoded_key = [0x4E, 0x55, 0x59, 0x51]
meta = 0x1A
key_bytes = bytes([b ^ meta for b in encoded_key])
key = key_bytes.decode()
print("Recovered key:", key)

encoded_flag = [
0x1C, 0x1B, 0x01, 0x30, 0x23, 0x7B, 0x30, 0x26, 0x0B, 0x3D,
0x70, 0x3D, 0x0B, 0x7E, 0x30, 0x14, 0x37, 0x7F, 0x73, 0x27,
0x75, 0x6E, 0x3E
]

decoded = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(encoded_flag)])
print("Decoded flag:", decoded.decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `reversing/Clock Work Memory/htb/solve.py`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Clock%20Work%20Memory/htb/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
