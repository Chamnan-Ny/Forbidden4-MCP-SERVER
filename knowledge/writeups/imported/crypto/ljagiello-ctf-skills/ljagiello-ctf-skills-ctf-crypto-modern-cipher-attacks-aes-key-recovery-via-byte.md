# CTF Crypto - Modern Cipher Attacks - AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E336C1BAC6489247`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-key-recovery-via-byte-by-byte-zeroing-oracle-confidence-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When a service allows selective zeroing of key bytes (e.g., via integer overflow in key slot indexing), recover the full AES key by testing one byte at a time.

## Concept

Apply the documented AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When a service allows selective zeroing of key bytes (e.g., via integer overflow in key slot indexing), recover the full AES key by testing one byte at a time.
- AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017)

## Tools

python

## Phases

### analysis: Recognize AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017)

When a service allows selective zeroing of key bytes (e.g., via integer overflow in key slot indexing), recover the full AES key by testing one byte at a time.

### exploitation: AES Key Recovery via Byte-by-Byte Zeroing Oracle (CONFidence CTF 2017)

Apply the documented aes key recovery via byte-by-byte zeroing oracle (confidence ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Service has key slots and a "regenerate" function with integer overflow
# offset = index * ENTRY_SIZE wraps around, allowing arbitrary byte zeroing

# Strategy: zero bytes progressively, brute-force each unknown byte
for byte_pos in range(16):
    # Zero all bytes EXCEPT byte_pos (by overflowing index calculation)
    zero_index = (target_offset * modinv(ENTRY_SIZE, 2**32)) % 2**32
    regenerate(zero_index)

    # Key is now: [0,0,...,key[byte_pos],...,0,0]
    # Brute-force the single non-zero byte (256 possibilities)
    known_ct = encrypt(known_pt)
    for guess in range(256):
        test_key = bytes([0]*byte_pos + [guess] + [0]*(15-byte_pos))
        if AES.new(test_key, AES.MODE_ECB).encrypt(known_pt) == known_ct:
            recovered_key[byte_pos] = guess
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-key-recovery-via-byte-by-byte-zeroing-oracle-confidence-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
