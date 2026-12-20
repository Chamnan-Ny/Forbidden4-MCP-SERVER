# Cipher Cascade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76FEECFAFD37A357`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Cipher Cascade/Cipher Cascade.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cipher%20Cascade/Cipher%20Cascade.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

cipher-cascade.zip contains cipher_cascade.txt. Its hint specifies the outer layers: Reverse, Base64, Hex, followed by an unknown transformation. Archive SHA-256: The encoded line is:

## Concept

cipher-cascade.zip contains cipher_cascade.txt. Its hint specifies the outer layers: Reverse, Base64, Hex, followed by an unknown transformation. Archive SHA-256: The encoded line is:

## Objective

Reproduce the documented solution for Cipher Cascade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproduce

## Tools

python, file

## Phases

### analysis: Reproduce

Run this against the extracted text file:

```python
import base64
import codecs
from pathlib import Path

text = Path("cipher_cascade.txt").read_text().strip().splitlines()[-1]
hex_text = base64.b64decode(text[::-1], validate=True).decode("ascii")
rotated = bytes.fromhex(hex_text).decode("ascii")
flag = codecs.decode(rotated, "rot_13")
assert flag == "<REDACTED_FLAG>"
print(flag)
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Cipher Cascade/Cipher Cascade.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cipher%20Cascade/Cipher%20Cascade.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
