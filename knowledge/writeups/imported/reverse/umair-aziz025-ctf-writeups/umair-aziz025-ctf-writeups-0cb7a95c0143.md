# Batcave Bitflips - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B28E0807D82C9306`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: UMass CTF 2026/writeups/Batcave Bitflips.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/UMass%20CTF%202026/writeups/Batcave%20Bitflips.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** UMass CTF 2026
**Difficulty:** 

## Description

Batman's new state-of-the-art AI agent has deleted all of the source code to the Batcave license verification program! There's an old debug version lying around, but that thing has been hit by more cosmic rays than Superman! Hints: 1. BatAI estimates there are 3 bugs 2. Rotation rotation rotation! 3. Something about that SBOX seems off...

## Concept

We are given an ELF 64-bit executable batcave_license_checker. Running or statically analyzing the binary reveals the following control flow: 1. It reads a LICENSE KEY from standard input. 2. It expands this key into a 64-byte state and runs a heavy hashing algorithm for over 12 million rounds (12513007 rounds). 3. The hash algorithm incorporates: A byte substitution layer using a 256-byte SBOX. A mixing layer XORing adjacent elements. A bitwise rotation layer. 4. The resulting hash is compared against a 32-byte EXPECTED buffer stored in the binary. 5. If the hash matches the EXPECTED buffer, it calls a decrypt_flag function to decrypt and print the FLAG buffer.

## Objective

Reproduce the documented solution for Batcave Bitflips - Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Script

## Tools

python

## Phases

### exploitation: Solution Script

Perform the documented Solution Script step.

```python
#!/usr/bin/env python3
from pathlib import Path

def solve():
    # Load the binary
    p = Path('batcave_license_checker').read_bytes()
    
    # Extract the EXPECTED and FLAG buffers
    # EXPECTED is located at offset 0x3040
    # FLAG is located at offset 0x3060
    expected = p[0x3040:0x3060]
    flag_enc = p[0x3060:0x3080]
    
    # Perform the XOR decryption
    decrypted_flag = bytes(f ^ e for f, e in zip(flag_enc, expected))
    
    # The flag is a null-terminated string, so extract up to the null byte
    flag = decrypted_flag.split(b'\x00')[0].decode()
    
    print(f"Recovered Flag: {flag}")

if __name__ == '__main__':
    solve()
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `UMass CTF 2026/writeups/Batcave Bitflips.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/UMass%20CTF%202026/writeups/Batcave%20Bitflips.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
