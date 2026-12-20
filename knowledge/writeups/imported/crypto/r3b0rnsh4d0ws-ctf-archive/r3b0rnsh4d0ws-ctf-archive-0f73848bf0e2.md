# Jersy CTF - Darkside (AES-256-CBC Decrypt)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1E9E8D374D76D1B`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/Jersy/Crypto/jersy_darkside_aes_cbc.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Jersy/Crypto/jersy_darkside_aes_cbc.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: Jersy Category: Crypto Challenge: Darkside Files: hash.bin, hash.txt, intercepted.txt

## Concept

CTF: Jersy Category: Crypto Challenge: Darkside Files: hash.bin, hash.txt, intercepted.txt

## Objective

Reproduce the documented solution for Jersy CTF - Darkside (AES-256-CBC Decrypt) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution

1. Parse intercepted.txt to extract key, IV, and ciphertext 2. Decrypt using PyCryptodome AES-CBC 3. Remove PKCS7 padding 4. Extract base64-encoded NV_MEM_DUMP from decrypted log: amN0ZntyZWxheV9zYWZlX21vZGVfYWN0aXZhdGVkXzIwMjZ9 5. Base64 decode → flag

```python
from Crypto.Cipher import AES
key = bytes.fromhex("ecf2584110823e9d31c049207f8034b923f213b52c1ea9a2a18661dc6063a400")
iv = bytes.fromhex("91e94784686346258e6acc81009edd65")
ct = bytes.fromhex(ciphertext_hex)
cipher = AES.new(key, AES.MODE_CBC, iv)
pt = cipher.decrypt(ct)
pt = pt[:-pt[-1]]  # remove PKCS7 padding
print(pt.decode())
```

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/Jersy/Crypto/jersy_darkside_aes_cbc.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Jersy/Crypto/jersy_darkside_aes_cbc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
