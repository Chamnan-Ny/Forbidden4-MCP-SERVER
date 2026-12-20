# CTF Crypto - Modern Cipher Attacks - Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3971FDE3D9594F8C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#bleichenbacher-pkcs1-v15-rsa-padding-oracle
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

RSA encryption with PKCS#1 v1.5 padding where the server reveals whether decrypted plaintext has valid 0x00 0x02 prefix. Adaptive chosen-ciphertext attack recovers the plaintext.

## Concept

Apply the documented Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle technique when a challenge shows the same pattern.

## Objective

Apply the documented Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- RSA encryption with PKCS#1 v1.5 padding where the server reveals whether decrypted plaintext has valid 0x00 0x02 prefix. Adaptive chosen-ciphertext attack recovers the plaintext.
- Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle

## Tools

python, gmpy2

## Phases

### analysis: Recognize Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle

RSA encryption with PKCS#1 v1.5 padding where the server reveals whether decrypted plaintext has valid 0x00 0x02 prefix. Adaptive chosen-ciphertext attack recovers the plaintext.

### exploitation: Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle

Apply the documented bleichenbacher / pkcs#1 v1.5 rsa padding oracle technique with challenge-specific parameters and inspect the result.

```python
import gmpy2

def bleichenbacher_oracle(c, n, e):
    """Returns True if RSA decryption has valid PKCS#1 v1.5 padding (0x00 0x02 prefix)."""
    resp = send_to_server(c)
    return resp.status_code != 400  # Server returns 400 on bad padding

def bleichenbacher_attack(c0, n, e, oracle, k):
    """
    c0: target ciphertext (integer)
    k: byte length of modulus (e.g., 256 for RSA-2048)
    """
    B = pow(2, 8 * (k - 2))

    # Step 1: Start with s1 = ceil(n / 3B)
    s = (n + 3 * B - 1) // (3 * B)

    # Step 2: Search for s where oracle(c0 * s^e mod n) is True
    while True:
        c_prime = (c0 * pow(s, e, n)) % n
        if oracle(c_prime, n, e):
            break
        s += 1

    # Step 3: Narrow interval [a, b] using s values
    # Repeat: find new s, narrow interval, until a == b
    # When interval collapses, plaintext = a * modinv(s, n) % n
    # (Full implementation requires interval tracking — use existing tools)
```

### analysis: Bleichenbacher / PKCS#1 v1.5 RSA Padding Oracle (implementation 2)

Apply the documented bleichenbacher / pkcs#1 v1.5 rsa padding oracle technique with challenge-specific parameters and inspect the result.

```bash
# ROBOT attack scanner (modern Bleichenbacher variant)
python3 robot-detect.py -H target.com

# TLS-Attacker framework
java -jar TLS-Attacker.jar -connect target:443 -workflow_type BLEICHENBACHER
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#bleichenbacher-pkcs1-v15-rsa-padding-oracle

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
