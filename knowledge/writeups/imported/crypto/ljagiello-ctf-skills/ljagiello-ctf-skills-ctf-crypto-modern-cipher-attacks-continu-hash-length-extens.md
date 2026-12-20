# CTF Crypto - Modern Cipher Attacks (Continued) - Hash Length Extension Attack (PlaidCTF 2014)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82357A7FB7928DB5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hash-length-extension-attack-plaidctf-2014
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server computes hash(SECRET || user_data) using MD5, SHA-1, or SHA-256 (Merkle-Damgard constructions). Given a valid hash and the original data, extend it with arbitrary appended data and compute a valid hash — without knowing the secret.

## Concept

Apply the documented Hash Length Extension Attack (PlaidCTF 2014) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hash Length Extension Attack (PlaidCTF 2014) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Server computes hash(SECRET || user_data) using MD5, SHA-1, or SHA-256 (Merkle-Damgard constructions). Given a valid hash and the original data, extend it with arbitrary appended d
- Hash Length Extension Attack (PlaidCTF 2014)

## Tools

python

## Phases

### analysis: Recognize Hash Length Extension Attack (PlaidCTF 2014)

Server computes hash(SECRET || user_data) using MD5, SHA-1, or SHA-256 (Merkle-Damgard constructions). Given a valid hash and the original data, extend it with arbitrary appended data and compute a valid hash — without knowing the secret.

### exploitation: Hash Length Extension Attack (PlaidCTF 2014)

Apply the documented hash length extension attack (plaidctf 2014) technique with challenge-specific parameters and inspect the result.

```bash
# Using HashPump (install: apt install hashpump)
hashpump --keylength 8 \
  --signature 'ef16c2bffbcf0b7567217f292f9c2a9a50885e01e002fa34db34c0bb916ed5c3' \
  --data 'original_data' \
  --additional ';admin=true'
# Outputs: new_signature and new_data (with padding bytes)
```

### analysis: Hash Length Extension Attack (PlaidCTF 2014) (implementation 2)

Apply the documented hash length extension attack (plaidctf 2014) technique with challenge-specific parameters and inspect the result.

```python
# Python: hashpumpy
import hashpumpy
new_hash, new_data = hashpumpy.hashpump(
    original_hash, original_data, append_data, secret_length
)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hash-length-extension-attack-plaidctf-2014

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
