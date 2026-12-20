---
id: ctf-crypto-modern-cipher-attacks-continued-rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016
name: CTF Crypto - Modern Cipher Attacks (Continued) - Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)
description: (rabit): Server encrypts flag with the Rabin cryptosystem (c = m^2 mod n) and provides an LSB oracle — for any ciphertext, it returns the least significant bit of the decrypted plaintext. Binary search recovers the full plaintext in log2(n) queries.
category: crypto
triggers: [rabin cryptosystem lsb parity oracle plaidctf 2016, rsa, crypto, ctf, modern, cipher, attacks, continued, rabin, cryptosystem]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-rabin-cryptosystem
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks (Continued) - Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016-72fb000.json` (`TECH-B280124BD87AD015`)
**Source validation:** `tested`

## When to use

- Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)
- rsa
- crypto

## Steps

### 1. Recognize Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

(rabit): Server encrypts flag with the Rabin cryptosystem (c = m^2 mod n) and provides an LSB oracle — for any ciphertext, it returns the least significant bit of the decrypted plaintext. Binary search recovers the full plaintext in log2(n) queries.

### 2. Rabin Cryptosystem LSB Parity Oracle (PlaidCTF 2016)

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

## Placeholders to review

`LSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
