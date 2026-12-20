# Bytes and Big Integers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C2F86AF23ED7F40`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Convert the following integer back into a message: 11515195063862318899931685488813747395775516287289682636499965282714637259206269 A large decimal integer is provided. The challenge requires converting it back into the original ASCII message using PyCryptodome's long_to_bytes() function.

## Concept

Reproduce the documented solution for Bytes and Big Integers and recover the flag.

## Objective

Reproduce the documented solution for Bytes and Big Integers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Script
- Flag

## Tools

python, pycryptodome

## Phases

### analysis: Script

long_to_bytes() converts the integer to its big-endian byte representation, then Python prints it as an ASCII string.

```python
#!/usr/bin/env python3

from Crypto.Util.number import long_to_bytes

ciphertext_int = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

print(long_to_bytes(ciphertext_int))
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Encoding/BytesAndBigIntegers/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
