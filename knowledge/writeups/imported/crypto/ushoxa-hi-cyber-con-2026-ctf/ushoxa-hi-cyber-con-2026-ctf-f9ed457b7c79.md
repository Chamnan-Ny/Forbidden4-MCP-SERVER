# Cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-041D541A54342BF2`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: android/Cipher/Cipher.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/android/Cipher/Cipher.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The spelling implemnetd is intentional: it is exactly what the decrypted record contained. The historical solve authenticated all 64 AES-GCM records; the flag was in the 48th record (zero-based index 47), titled “Archived security memo.”

## Concept

The spelling implemnetd is intentional: it is exactly what the decrypted record contained. The historical solve authenticated all 64 AES-GCM records; the flag was in the 48th record (zero-based index 47), titled “Archived security memo.”

## Objective

Reproduce the documented solution for Cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Result
- Recover the passphrase
- Decrypt and authenticate

## Tools

python, pycryptodome

## Phases

### analysis: Result

The spelling implemnetd is intentional: it is exactly what the decrypted record contained. The historical solve authenticated all 64 AES-GCM records; the flag was in the 48th record (zero-based index 47), titled “Archived security memo.”

**Expected:** <REDACTED_FLAG>

### exploitation: Recover the passphrase

Reverse the resource masks and reproduce Java's 48-bit Random generator. The word table consists of 256 eight-byte words recovered from m4.bin. The verifier is 16 bytes recovered from n3.bin; its decoded value was f3840a2b902c711f0ac8f924c295e815. The seed range began at 764149760 (0x2d8c0000). Each candidate selected six words, joined them with hyphens, and appended a two-digit suffix. Test the derived root using the first 16 bytes of HMAC-SHA256 over cipher-verifier-v3. The matching seed was 7

**Expected:** smxvoisk-fcxfgnpl-poznukfv-zxpmztpo-yanlxwmm-yanlxwmm-42

### exploitation: Decrypt and authenticate

Extract res/raw/p7.bin from the APK, then run this Python code with PyCryptodome installed. It reproduces the final decryption using the recovered passphrase rather than rerunning the seed search.

```python
from pathlib import Path
import hashlib, hmac
from Crypto.Cipher import AES

blob = Path('p7.bin').read_bytes()
assert blob[:5] == b'V1LT\x03'
salt = blob[5:21]
password = b'smxvoisk-fcxfgnpl-poznukfv-zxpmztpo-yanlxwmm-yanlxwmm-42'
root = hashlib.pbkdf2_hmac('sha256', password, salt, 32768)
assert root.hex() == '2803a69149bea3d3535a6ae6073cfb21c76f5ddeebcf7e6b719cbbd3ffb47879'
prk = hmac.digest(salt, root, 'sha256')
pos = 22
for _ in range(blob[21]):
    index = blob[pos]
    nonce = blob[pos+1:pos+13]
    size = int.from_bytes(blob[pos+13:pos+15], 'big')
    encrypted = blob[pos+15:pos+15+size]
    pos += 15 + size
    key = hmac.digest(prk, b'v1' + bytes([index]) + b'\x01', 'sha256')
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    cipher.update(b'V1LT' + bytes([index]))
    plain = cipher.decrypt_and_verify(encrypted[:-16], encrypted[-16:])
    if b'<REDACTED_FLAG>' in plain:
        print(plain.decode())
assert pos == len(blob)
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `android/Cipher/Cipher.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/android/Cipher/Cipher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
