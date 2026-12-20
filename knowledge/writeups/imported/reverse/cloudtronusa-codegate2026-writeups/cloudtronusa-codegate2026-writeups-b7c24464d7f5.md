# rev/bean-generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CB39C5944BE5CB5`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: rev/bean-generator.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/bean-generator.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a reversing challenge built around a stripped ELF encoder named prob and a target file named flag.bean. The binary takes a PNG, transforms it into a custom .bean format, and writes the result back out. The goal is to reverse that transformation and recover the original image containing the flag.

## Concept

This is a reversing challenge built around a stripped ELF encoder named prob and a target file named flag.bean. The binary takes a PNG, transforms it into a custom .bean format, and writes the result back out. The goal is to reverse that transformation and recover the original image containing the flag.

## Objective

Reproduce the documented solution for rev/bean-generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit Chain
- Final Solve

## Tools

python, file, pycryptodome

## Phases

### exploitation: Exploit Chain

1. Open the binary in a disassembler and identify the custom file format. The output always starts with BEAN\x01, so the remaining bytes are the encrypted payload. 2. In .rodata, there is a 256-byte AES S-box and a 16-byte constant at the end of the table. That constant is the AES key: 3. The main loop reads 3 random bytes from /dev/urandom and builds a 16-byte block in this layout: 4. That block is AES-encrypted and XORed with the PNG data, which makes the scheme a custom CTR-style stream ciphe

**Expected:** c4f1a9e87d5c2b9f61e8d4a0bb1293de
...
nonce[3] || "BEANv1" || 00 00 00 || counter_be32
...
89 50 4e 47 0d 0a 1a 0a 00 00 00 0d 49 48 44 52
...
AES(key, nonce || "BEANv1" || 00 00 00 || 00 00 00 00) == keystream_block_0
...
<REDACTED_FLAG>

### exploitation: Final Solve

Run it with: Note: this expects the encrypted file is at ./for_user/flag.bean and will save the decrypted image at ./for_user/flag.png. View the image to reveal the flag.

```bash
python3 solve.py
```

**Expected:** #!/usr/bin/env python3

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from Crypto.Cipher import AES

KEY = bytes.fromhex("c4f1a9e87d5c2b9f61e8d4a0bb1293de")
BEAN_HEADER = b"BEAN\x01"
KNOWN_PNG_BLOCK = bytes.fromhex("89504e470d0a1a0a0000000d49484452")
CTR_PREFIX = b"BEANv1"
NONCE_SEARCH_CHUNK = 1_000_000

def xor_bytes(left: bytes, right: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(left, right))

def recover_nonce(aes: AES, first_cipher_block: bytes) -> bytes:
    target_keystream = xor_bytes(first_cipher_block, KNOWN_PNG_BLOCK)
    suffix = CTR_PREFIX + b"\x00" * 7

    for start in range(0, 1 > 8) & 0x

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `rev/bean-generator.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/rev/bean-generator.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
