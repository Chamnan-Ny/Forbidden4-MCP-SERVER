# CTF Crypto - Modern Cipher Attacks (Continued) - Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D11B3F7931E62371`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#blum-goldwasser-bit-extension-oracle-plaidctf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Exploit a decryption oracle for Blum-Goldwasser-style encryption by extending ciphertext length by one bit per query to leak plaintext via parity.

## Concept

Apply the documented Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Exploit a decryption oracle for Blum-Goldwasser-style encryption by extending ciphertext length by one bit per query to leak plaintext via parity.
- Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013)

## Tools

python

## Phases

### analysis: Recognize Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013)

Exploit a decryption oracle for Blum-Goldwasser-style encryption by extending ciphertext length by one bit per query to leak plaintext via parity.

### exploitation: Blum-Goldwasser Bit-Extension Oracle (PlaidCTF 2013)

Apply the documented blum-goldwasser bit-extension oracle (plaidctf 2013) technique with challenge-specific parameters and inspect the result.

```python
# Iterative plaintext recovery via bit-extension
for i in range(msg_length):
    extended_c = original_c << 1        # Shift ciphertext left by 1
    new_y = pow(original_y, 2, N)       # Advance squaring sequence
    response = oracle(extended_c, new_y, msg_length + 1)
    leaked_bit = response & 1           # LSB reveals one plaintext bit
    plaintext_bits.append(leaked_bit)
    original_y = new_y
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#blum-goldwasser-bit-extension-oracle-plaidctf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
