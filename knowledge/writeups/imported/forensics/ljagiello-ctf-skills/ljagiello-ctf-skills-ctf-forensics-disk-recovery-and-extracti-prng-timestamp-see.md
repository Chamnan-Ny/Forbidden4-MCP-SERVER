# CTF Forensics - Disk Recovery and Extraction Patterns - PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-977D4DCC5AEA032B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#prng-timestamp-seed-brute-force-for-encryption-key-recovery-csaw-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When encryption keys are generated from PRNG seeded with timestamps, brute-force the seed:

## Concept

Apply the documented PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When encryption keys are generated from PRNG seeded with timestamps, brute-force the seed:
- PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015)

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015)

When encryption keys are generated from PRNG seeded with timestamps, brute-force the seed:

### exploitation: PRNG Timestamp Seed Brute-Force for Encryption Key Recovery (CSAW 2015)

Apply the documented prng timestamp seed brute-force for encryption key recovery (csaw 2015) technique with challenge-specific parameters and inspect the result.

```python
import struct
from Crypto.Cipher import AES

# Ruby-compatible Random implementation (or use ctypes for C rand)
for seed in range(timestamp - 86400, timestamp + 86400):
    rng = RandomWithSeed(seed)
    key = bytes([rng.rand(256) for _ in range(32)])  # AES-256
    iv = bytes([rng.rand(256) for _ in range(16)])

    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)

    # Validate: check for known file signatures
    if plaintext[:4] == b'\x89PNG' or plaintext[:2] == b'\xff\xd8':
        print(f"Found key with seed: {seed}")
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#prng-timestamp-seed-brute-force-for-encryption-key-recovery-csaw-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
