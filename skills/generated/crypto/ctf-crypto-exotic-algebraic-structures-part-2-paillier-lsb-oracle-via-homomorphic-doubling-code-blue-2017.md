---
id: ctf-crypto-exotic-algebraic-structures-part-2-paillier-lsb-oracle-via-homomorphic-doubling-code-blue-2017
name: CTF Crypto - Exotic Algebraic Structures (Part 2) - Paillier LSB Oracle via Homomorphic Doubling (CODE BLUE 2017)
description: Paillier encryption is additively homomorphic: multiplying a ciphertext by itself (ct^2 mod n^2) doubles the plaintext. Doubling repeatedly and observing when the LSB changes (due to modular reduction by n) reveals plaintext bits one at a time — a binary search identical to the RSA LSB oracle.
category: crypto
triggers: [paillier lsb oracle via homomorphic doubling code blue 2017, rsa, crypto, ctf, exotic, algebraic, structures, part, paillier, lsb]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-p-paillier-lsb-oracl
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Exotic Algebraic Structures (Part 2) - Paillier LSB Oracle via Homomorphic Doubling (CODE BLUE 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-exotic-algebraic-structures-p-paillier-lsb-oracle-via-homomorphic-doubling-code--efb5579.json` (`TECH-00A2207F4EF697A7`)
**Source validation:** `tested`

## When to use

- Paillier LSB Oracle via Homomorphic Doubling (CODE BLUE 2017)
- rsa
- crypto

## Steps

### 1. Recognize Paillier LSB Oracle via Homomorphic Doubling (CODE BLUE 2017)

Paillier encryption is additively homomorphic: multiplying a ciphertext by itself (ct^2 mod n^2) doubles the plaintext. Doubling repeatedly and observing when the LSB changes (due to modular reduction by n) reveals plaintext bits one at a time — a binary search identical to the RSA LSB oracle.

### 2. Paillier LSB Oracle via Homomorphic Doubling (CODE BLUE 2017)

Apply the documented paillier lsb oracle via homomorphic doubling (code blue 2017) technique with challenge-specific parameters and inspect the result.

```python
def paillier_double(ct, n):
    """Homomorphically double the plaintext."""
    return pow(ct, 2, n * n)

def recover_plaintext(ct, oracle_lsb, n):
    """Oracle returns LSB of decrypted plaintext."""
    lower, upper = 0, n
    current_ct = ct
    for _ in range(n.bit_length()):
        current_ct = paillier_double(current_ct)
        lsb = oracle_lsb(current_ct)
        mid = (lower + upper) // 2
        if lsb == 1:
            lower = mid  # plaintext > n/2, wraparound occurred
        else:
            upper = mid
    return lower

# Alternative: homomorphic subtraction to isolate each bit
def paillier_encrypt_scalar(m, n, g=None):
    """Encrypt scalar m under Paillier (with r=1 for known randomness)."""
    g = g or (n + 1)
    return pow(g, m, n * n)  # simplified (r=1)

def subtract_plaintext(ct, val, n):
    """Compute E(pt - val) = ct * E(-val) mod n^2."""
    neg_enc = paillier_encrypt_scalar(n - val, n)
    return (ct * neg_enc) % (n * n)
```

## Placeholders to review

`LSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
