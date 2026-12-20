# CTF Crypto - Classic Ciphers - 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-239F8F66267BC14E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#16-byte-xor-block-cipher-structural-reversal-h4ckc0n-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(custom XOR block cipher): Encryption operates on 16-byte blocks split into four 4-byte lanes. Each output byte is an XOR of several input bytes from the same block; one lane can be recovered as the XOR of the other three.

## Concept

Apply the documented 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (custom XOR block cipher): Encryption operates on 16-byte blocks split into four 4-byte lanes. Each output byte is an XOR of several input bytes from the same block; one lane can b
- 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

## Tools

python

## Phases

### analysis: Recognize 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

(custom XOR block cipher): Encryption operates on 16-byte blocks split into four 4-byte lanes. Each output byte is an XOR of several input bytes from the same block; one lane can be recovered as the XOR of the other three.

### exploitation: 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

Apply the documented 16-byte xor block cipher structural reversal (h4ckc0n 2018) technique with challenge-specific parameters and inspect the result.

```python
def decrypt(ciphertext):
    out = bytearray()
    for i in range(0, len(ciphertext), 16):
        for j in range(4):
            xorsum = 0
            for k in range(4):
                if k != j:
                    for l in range(i + k*4, i + k*4 + 4):
                        xorsum ^= ciphertext[l]
            for m in range(i + j*4, i + j*4 + 4):
                out.append(ciphertext[m] ^ xorsum)
    return bytes(out)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#16-byte-xor-block-cipher-structural-reversal-h4ckc0n-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
