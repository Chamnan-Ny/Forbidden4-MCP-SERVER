# Base64

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDE4170A6BFFF67C`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/Encoding/Base64/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/Base64/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Take the hex string below, decode it into bytes and then encode it into Base64. 72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf

## Concept

Take the hex string below, decode it into bytes and then encode it into Base64. 72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf

## Objective

Reproduce the documented solution for Base64 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Script
- Flag

## Tools

python

## Phases

### analysis: Script

bytes.fromhex() converts each hex pair to the corresponding byte value. base64.b64encode() takes the resulting bytes object and returns its Base64 encoding as a bytes object containing only printable ASCII characters.

```python
#!/usr/bin/env python3

import base64

hex_string = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

raw_bytes = bytes.fromhex(hex_string)

print(base64.b64encode(raw_bytes))
```

**Expected:** returns its Base64 encoding as a bytes object containing only printable ASCII characters.

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** crypto/.../

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/Encoding/Base64/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/Base64/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
