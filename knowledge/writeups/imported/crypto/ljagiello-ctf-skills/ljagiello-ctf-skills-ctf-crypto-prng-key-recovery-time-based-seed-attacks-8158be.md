# CTF Crypto - PRNG & Key Recovery - Time-Based Seed Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0B597C50C6D2189`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#time-based-seed-attacks
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When encryption uses time-based PRNG seed: Attack approach: 1. Username: Extract from metadata, email headers, challenge context 2. Timestamp: Get from file metadata (ZIP, exiftool) 3. Random bits: Check for hardcoded seed in binary, or bruteforce if small range

## Concept

Apply the documented Time-Based Seed Attacks technique when a challenge shows the same pattern.

## Objective

Apply the documented Time-Based Seed Attacks technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- When encryption uses time-based PRNG seed: Attack approach: 1. Username: Extract from metadata, email headers, challenge context 2. Timestamp: Get from file metadata (ZIP, exiftool
- Time-Based Seed Attacks

## Tools

python, file, exiftool

## Phases

### analysis: Recognize Time-Based Seed Attacks

When encryption uses time-based PRNG seed: Attack approach: 1. Username: Extract from metadata, email headers, challenge context 2. Timestamp: Get from file metadata (ZIP, exiftool) 3. Random bits: Check for hardcoded seed in binary, or bruteforce if small range

### exploitation: Time-Based Seed Attacks

Apply the documented time-based seed attacks technique with challenge-specific parameters and inspect the result.

```python
seed = f"{username}_{timestamp}_{random_bits}"
```

### analysis: Time-Based Seed Attacks (implementation 2)

Apply the documented time-based seed attacks technique with challenge-specific parameters and inspect the result.

```bash
# Set timezone to match target
TZ=Pacific/Galapagos exiftool file.enc
# Look for File Modification Date/Time
```

### analysis: Time-Based Seed Attacks (implementation 3)

Apply the documented time-based seed attacks technique with challenge-specific parameters and inspect the result.

```python
from datetime import datetime
import random

for ms in range(1000):
    ts = f"2021-02-09!07:23:54.{ms:03d}"
    seed = f"{username}_{ts}_{rdata}"
    rng = random.Random()
    rng.seed(seed)
    key = bytes(rng.getrandbits(8) for _ in range(32))
    if try_decrypt(ciphertext, key):
        print(f"Found seed: {seed}")
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#time-based-seed-attacks

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
