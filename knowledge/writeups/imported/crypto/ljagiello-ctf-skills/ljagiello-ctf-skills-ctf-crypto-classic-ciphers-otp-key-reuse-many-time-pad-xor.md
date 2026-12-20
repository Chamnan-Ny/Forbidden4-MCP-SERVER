# CTF Crypto - Classic Ciphers - OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B9025292952BF00`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#otp-key-reuse-many-time-pad-xor-bypass-ctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Once More Unto the Same Wind): Two ciphertexts encrypted with the same OTP key. Known plaintext for one message enables recovery of the other.

## Concept

Apply the documented OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Once More Unto the Same Wind): Two ciphertexts encrypted with the same OTP key. Known plaintext for one message enables recovery of the other.
- OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025)

## Tools

python, pwntools

## Phases

### analysis: Recognize OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025)

(Once More Unto the Same Wind): Two ciphertexts encrypted with the same OTP key. Known plaintext for one message enables recovery of the other.

### exploitation: OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025)

Apply the documented otp key reuse / many-time pad xor (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```python
from pwn import xor

c1 = bytes.fromhex("7713283f5e9979...")
c2 = bytes.fromhex("740b393f4c8b67...")

# If one plaintext is known (or guessable, e.g., padded 'A' chars)
known_plaintext = b"A" * len(c1)
flag = xor(xor(c1, c2), known_plaintext)
print(flag)
```

### analysis: OTP Key Reuse / Many-Time Pad XOR (BYPASS CTF 2025) (implementation 2)

Apply the documented otp key reuse / many-time pad xor (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```python
def crib_drag(c1, c2, crib, max_pos=None):
    """Slide known word across XOR of two ciphertexts."""
    xored = xor(c1[:min(len(c1), len(c2))], c2[:min(len(c1), len(c2))])
    for pos in range(len(xored) - len(crib)):
        candidate = xor(xored[pos:pos+len(crib)], crib)
        if all(32 <= b < 127 for b in candidate):
            print(f"pos {pos}: {candidate}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#otp-key-reuse-many-time-pad-xor-bypass-ctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
