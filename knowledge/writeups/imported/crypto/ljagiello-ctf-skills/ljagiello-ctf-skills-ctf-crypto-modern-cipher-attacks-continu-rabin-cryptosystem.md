# CTF Crypto - Modern Cipher Attacks (Continued) - Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B280124BD87AD015`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(rabit): Server encrypts flag with the Rabin cryptosystem (c = m^2 mod n) and provides an LSB oracle — for any ciphertext, it returns the least significant bit of the decrypted plaintext. Binary search recovers the full plaintext in log2(n) queries.

## Concept

Apply the documented Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (rabit): Server encrypts flag with the Rabin cryptosystem (c = m^2 mod n) and provides an LSB oracle — for any ciphertext, it returns the least significant bit of the decrypted pla
- Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

(rabit): Server encrypts flag with the Rabin cryptosystem (c = m^2 mod n) and provides an LSB oracle — for any ciphertext, it returns the least significant bit of the decrypted plaintext. Binary search recovers the full plaintext in log2(n) queries.

### exploitation: Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

Apply the documented rabin cryptosystem lsb parity oracle (plaidctf 2016) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import long_to_bytes

def lsb_oracle_attack(enc_flag, N, oracle_fn):
    """Recover plaintext from Rabin/RSA LSB oracle via binary search."""
    lower = 0
    upper = N
    C = enc_flag
    # Rabin: encrypt(2,N) = 4; multiplying ciphertext by 4 doubles plaintext
    e2 = pow(2, 2, N)  # For Rabin; use pow(2, e, N) for RSA

    for i in range(N.bit_length()):
        C = (e2 * C) % N  # Multiply plaintext by 2
        lsb = oracle_fn(C)
        if lsb == 1:
            # 2*m > N (odd remainder after mod), increase lower bound
            lower = (upper + lower) // 2
        else:
            # 2*m < N (even remainder), decrease upper bound
            upper = (upper + lower) // 2
        # Progressive decryption visible:
        print(long_to_bytes(upper))
    return upper
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
