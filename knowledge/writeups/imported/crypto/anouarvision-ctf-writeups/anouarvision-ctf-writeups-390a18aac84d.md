# ASCII

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2830FE3C8C9AFF7`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/Encoding/ASCII/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/ASCII/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Convert the following integer array to its corresponding ASCII characters to obtain the flag. [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125] No script is provided this time. The challenge supplies a raw list of integers and asks us to decode it manually or programmatically using Python's chr() function.

## Concept

Convert the following integer array to its corresponding ASCII characters to obtain the flag. [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125] No script is provided this time. The challenge supplies a raw list of integers and asks us to decode it manually or programmatically using Python's chr() function.

## Objective

Reproduce the documented solution for ASCII and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Script
- Flag

## Tools

python

## Phases

### analysis: Script

The list comprehension iterates over each integer code in ascii_codes, applies chr() to obtain the corresponding character, and "".join() concatenates all characters into a single string.

```python
#!/usr/bin/env python3

ascii_codes = [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125]

print("".join(chr(code) for code in ascii_codes))
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
crypto{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/Encoding/ASCII/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/ASCII/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
