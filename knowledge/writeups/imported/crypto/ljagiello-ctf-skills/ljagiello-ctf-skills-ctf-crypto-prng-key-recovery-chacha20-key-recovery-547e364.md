# CTF Crypto - PRNG & Key Recovery - ChaCha20 Key Recovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ADA7E5433688EE2C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#chacha20-key-recovery
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When ChaCha20 key is derived from recoverable data:

## Concept

Apply the documented ChaCha20 Key Recovery technique when a challenge shows the same pattern.

## Objective

Apply the documented ChaCha20 Key Recovery technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When ChaCha20 key is derived from recoverable data:
- ChaCha20 Key Recovery

## Tools

python, ghidra, pycryptodome

## Phases

### analysis: Recognize ChaCha20 Key Recovery

When ChaCha20 key is derived from recoverable data:

### exploitation: ChaCha20 Key Recovery

Apply the documented chacha20 key recovery technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import ChaCha20

# If key derived from predictable source (timestamp, PID, etc.)
for candidate_key in generate_candidates():
    cipher = ChaCha20.new(key=candidate_key, nonce=nonce)
    plaintext = cipher.decrypt(ciphertext)
    if is_valid(plaintext):  # Check for expected format
        print(f"Key found: {candidate_key.hex()}")
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#chacha20-key-recovery

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
