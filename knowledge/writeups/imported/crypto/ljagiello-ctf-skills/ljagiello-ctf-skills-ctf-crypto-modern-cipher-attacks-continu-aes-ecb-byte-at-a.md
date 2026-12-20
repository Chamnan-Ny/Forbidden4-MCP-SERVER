# CTF Crypto - Modern Cipher Attacks (Continued) - AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35E74937C45A4889`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-ecb-byte-at-a-time-chosen-plaintext-abctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Encryption Service): Server encrypts user_input || secret_suffix under AES-ECB. Recover the secret suffix one byte at a time by controlling the input length.

## Concept

Apply the documented AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Encryption Service): Server encrypts user_input || secret_suffix under AES-ECB. Recover the secret suffix one byte at a time by controlling the input length.
- AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016)

## Tools

python, pwntools

## Phases

### analysis: Recognize AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016)

(Encryption Service): Server encrypts user_input || secret_suffix under AES-ECB. Recover the secret suffix one byte at a time by controlling the input length.

### exploitation: AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016)

Apply the documented aes-ecb byte-at-a-time chosen plaintext (abctf 2016) technique with challenge-specific parameters and inspect the result.

```python
from pwn import *
import cryptanalib as ca  # FeatherDuster's cryptanalib

def oracle(pt):
    """Send plaintext, receive ECB-encrypted ciphertext."""
    r = remote('target', 7765)
    r.recvuntil('Send me some hex-encoded data to encrypt:\n')
    r.sendline(pt.hex())
    r.recvuntil('Here you go:')
    ct = bytes.fromhex(r.recvline().strip().decode())
    r.close()
    return ct

# Automated byte-at-a-time recovery
flag = ca.ecb_cpa_decrypt(oracle, block_size=16, verbose=True)
print(flag)
```

### analysis: AES-ECB Byte-at-a-Time Chosen Plaintext (ABCTF 2016) (implementation 2)

Apply the documented aes-ecb byte-at-a-time chosen plaintext (abctf 2016) technique with challenge-specific parameters and inspect the result.

```python
block_size = 16
known = b''

for i in range(len(secret)):
    # Pad so next unknown byte is at end of a block
    pad_len = block_size - 1 - (len(known) % block_size)
    pad = b'A' * pad_len

    # Get target block
    target_ct = oracle(pad)
    target_block_idx = (pad_len + len(known)) // block_size
    target_block = target_ct[target_block_idx*16:(target_block_idx+1)*16]

    # Try all 256 byte values
    for byte_val in range(256):
        test = pad + known + bytes([byte_val])
        test_ct = oracle(test)
        if test_ct[target_block_idx*16:(target_block_idx+1)*16] == target_block:
            known += bytes([byte_val])
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-ecb-byte-at-a-time-chosen-plaintext-abctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
