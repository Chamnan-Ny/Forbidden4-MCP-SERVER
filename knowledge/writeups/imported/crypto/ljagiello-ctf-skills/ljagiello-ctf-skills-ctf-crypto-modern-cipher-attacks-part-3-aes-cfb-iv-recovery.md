# CTF Crypto - Modern Cipher Attacks (Part 3) - AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F6E4D042E0FC0B3A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#aes-cfb-iv-recovery-from-timestamp-seeded-prng-sha2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Ransomware encrypts files with AES-CFB using a hardcoded password from bash_history. The IV is derived from random.choice() seeded with int(time()) at encryption time. The file's mtime (preserved by the filesystem) equals the exact seed used, enabling full decryption without the private key.

## Concept

Apply the documented AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Ransomware encrypts files with AES-CFB using a hardcoded password from bash_history. The IV is derived from random.choice() seeded with int(time()) at encryption time. The file's m
- AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017)

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017)

Ransomware encrypts files with AES-CFB using a hardcoded password from bash_history. The IV is derived from random.choice() seeded with int(time()) at encryption time. The file's mtime (preserved by the filesystem) equals the exact seed used, enabling full decryption without the private key.

### exploitation: AES-CFB IV Recovery from Timestamp-Seeded PRNG (SHA2017)

Apply the documented aes-cfb iv recovery from timestamp-seeded prng (sha2017) technique with challenge-specific parameters and inspect the result.

```python
import random, os, string, base64
from Crypto.Cipher import AES

password = b'hardcoded_password_from_bash_history'
img = 'encrypted_file.enc'

# File mtime IS the random seed used at encryption time
random.seed(int(os.stat(img).st_mtime))
iv = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(16))

aes = AES.new(password, AES.MODE_CFB, iv.encode())
with open(img, 'rb') as f:
    ciphertext = base64.b64decode(f.read())
plaintext = aes.decrypt(ciphertext)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#aes-cfb-iv-recovery-from-timestamp-seeded-prng-sha2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
