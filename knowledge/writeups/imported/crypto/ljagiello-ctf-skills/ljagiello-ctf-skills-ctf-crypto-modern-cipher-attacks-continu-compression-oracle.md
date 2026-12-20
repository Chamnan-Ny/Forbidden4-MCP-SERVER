# CTF Crypto - Modern Cipher Attacks (Continued) - Compression Oracle / CRIME-Style Attack (BCTF 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68E6EEAAFD4A0ECD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#compression-oracle-crime-style-attack-bctf-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server compresses plaintext (LZW, zlib, etc.) before encrypting. By observing ciphertext length changes with chosen plaintexts, leak the unknown plaintext character-by-character.

## Concept

Apply the documented Compression Oracle / CRIME-Style Attack (BCTF 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Compression Oracle / CRIME-Style Attack (BCTF 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server compresses plaintext (LZW, zlib, etc.) before encrypting. By observing ciphertext length changes with chosen plaintexts, leak the unknown plaintext character-by-character.
- Compression Oracle / CRIME-Style Attack (BCTF 2015)

## Tools

python

## Phases

### analysis: Recognize Compression Oracle / CRIME-Style Attack (BCTF 2015)

Server compresses plaintext (LZW, zlib, etc.) before encrypting. By observing ciphertext length changes with chosen plaintexts, leak the unknown plaintext character-by-character.

### exploitation: Compression Oracle / CRIME-Style Attack (BCTF 2015)

Apply the documented compression oracle / crime-style attack (bctf 2015) technique with challenge-specific parameters and inspect the result.

```python
import base64
import string

def oracle(plaintext):
    """Send chosen plaintext, get ciphertext length."""
    resp = send_to_server(plaintext)
    return len(base64.b64decode(resp))

# Baseline: empty input
base_len = oracle("")

# Recover secret byte-by-byte
known = ""
for pos in range(secret_length):
    for c in string.printable:
        candidate = known + c
        length = oracle(candidate)
        if length <= base_len + len(known):  # Compressed = match
            known += c
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#compression-oracle-crime-style-attack-bctf-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
