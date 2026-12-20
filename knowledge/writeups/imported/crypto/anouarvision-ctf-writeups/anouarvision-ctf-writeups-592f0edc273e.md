# Hex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01EC767BBB34DE79`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/Encoding/Hex/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/Hex/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Decode the following hex string back into bytes to obtain the flag. 63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d No script is provided. The challenge supplies a raw hexadecimal string and asks us to convert it back to its ASCII representation using Python's bytes.fromhex() function.

## Concept

Reproduce the documented solution for Hex and recover the flag.

## Objective

Reproduce the documented solution for Hex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Script
- Flag

## Tools

python

## Phases

### analysis: Script

bytes.fromhex() takes a hexadecimal string, splits it into pairs of digits, converts each pair to the corresponding byte value, and returns a bytes object. Printing it directly displays the ASCII representation of those bytes.

```python
#!/usr/bin/env python3

hex_string = "63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d"

print(bytes.fromhex(hex_string))
```

**Expected:** returns a bytes object.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
crypto{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/Encoding/Hex/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/Hex/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
