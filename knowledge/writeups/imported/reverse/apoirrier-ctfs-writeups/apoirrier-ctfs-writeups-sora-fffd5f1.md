# Sora

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92FA3553013A0E70`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Reversing/sora.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/sora.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

This obnoxious kid with spiky hair keeps telling me his key can open all doors. Can you generate a key to open this program before he does? Connect to challenges.auctf.com 30004

## Concept

Reproduce the documented solution for Sora and recover the flag.

## Objective

Reproduce the documented solution for Sora and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file, ghidra

## Phases

### exploitation: Solution

We decompile the binary using Ghidra, and see that it encrypts the input string and then compares it to the key encrypted with the same function. We just reverse the encryption function and give it the encrypted key found in the file. The key is try_to_break_meG. This gives us the flag. Flag:

```python
secret = b"aQLpavpKQcCVpfcg"

key = []

for i in range(len(secret)):
    for c in range(65, 122):
        if (c * 8 + 0x13) % 0x3d + 0x41 == secret[i]:
            key.append(c)
            print(key)

print("".join([chr(c) for c in key]))
```

**Expected:** gives us the flag.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Reversing/sora.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/sora.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
