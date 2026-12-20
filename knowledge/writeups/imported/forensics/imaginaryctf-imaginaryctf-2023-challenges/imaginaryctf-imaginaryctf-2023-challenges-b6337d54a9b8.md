# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB957CE30FA33B36`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Forensics/crypto/challenge/solve.py
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Forensics/crypto/challenge/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

struct with public/private keys at 0x00555555df95b8

## Concept

struct with public/private keys at 0x00555555df95b8

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- forensics

## Tools

pwntools, pycryptodome

## Phases

### analysis: Review the documented script

struct with public/private keys at 0x00555555df95b8

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
from pwn import *
from Crypto.Util.number import *

core = Corefile('./core')

# struct with public/private keys at 0x00555555df95b8
n = bytes_to_long(core.read(0x00555555d1a440, 4096//8)[::-1])
e = 65537 # guessed
d = bytes_to_long(core.read(0x00555555dfb9b0, 4096//8)[::-1])

c = bytes_to_long(open("flag.enc", "rb").read())
print(long_to_bytes(pow(c,d,n)))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Forensics/crypto/challenge/solve.py`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Forensics/crypto/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
