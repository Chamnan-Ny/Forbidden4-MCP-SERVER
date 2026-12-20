# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Hash Length Extension Attack (ASIS CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFEC3864DB270510`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-infra.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#hash-length-extension-attack-asis-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Merkle-Damgård hash functions (MD5, SHA-1, SHA-256) used as MAC = H(secret || message) are vulnerable to length extension. Given H(secret || message) and the length of secret, an attacker can compute H(secret || message || padding || extension) without knowing the secret. The internal hash state at the end of the original digest is sufficient to continue hashing.

## Concept

Apply the documented Hash Length Extension Attack (ASIS CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hash Length Extension Attack (ASIS CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Merkle-Damgård hash functions (MD5, SHA-1, SHA-256) used as MAC = H(secret || message) are vulnerable to length extension. Given H(secret || message) and the length of secret, an a
- Hash Length Extension Attack (ASIS CTF 2017)

## Tools

python

## Phases

### analysis: Recognize Hash Length Extension Attack (ASIS CTF 2017)

Merkle-Damgård hash functions (MD5, SHA-1, SHA-256) used as MAC = H(secret || message) are vulnerable to length extension. Given H(secret || message) and the length of secret, an attacker can compute H(secret || message || padding || extension) without knowing the secret. The internal hash state at the end of the original digest is sufficient to continue hashing.

### exploitation: Hash Length Extension Attack (ASIS CTF 2017)

Apply the documented hash length extension attack (asis ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Vulnerable MAC construction:
import hashlib
mac = hashlib.sha256(secret + message).hexdigest()
# Server sends: mac + message to client, verifies by recomputing H(secret || message)

# Attack: extend the message without knowing the secret
# hashpumpy does the heavy lifting:
import hashpumpy

original_mac = "a1b2c3..."     # known hash
original_msg = b"user=alice"   # known message
secret_len   = 16              # known or brute-forced (try 1-100)
extension    = b"&admin=true"  # data to append

new_mac, new_msg = hashpumpy.hashpump(
    original_mac,   # original hexdigest
    original_msg,   # original data (without secret)
    extension,      # data to append
    secret_len      # secret length
)

# new_msg = original_msg + padding + extension
# new_mac = valid H(secret || new_msg) without knowing secret
```

### analysis: Hash Length Extension Attack (ASIS CTF 2017) (implementation 2)

Apply the documented hash length extension attack (asis ctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Alternative: hash_extender tool
hash_extender \
    --data "user=alice" \
    --secret-min 1 --secret-max 50 \
    --append "&admin=true" \
    --signature "a1b2c3..." \
    --format sha256

# Or: manual Python with hashpumpy, brute-force secret length
for length in range(1, 101):
    new_mac, new_msg = hashpumpy.hashpump(orig_mac, orig_msg, extension, length)
    r = requests.get(url, params={"data": new_msg.hex(), "mac": new_mac})
    if "success" in r.text:
        print(f"Secret length: {length}, Flag: {r.text}")
        break
```

### analysis: Hash Length Extension Attack (ASIS CTF 2017) (implementation 3)

Apply the documented hash length extension attack (asis ctf 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** original_msg || 0x80 || 0x00...0x00 || length_in_bits (8 bytes big-endian)

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-infra.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#hash-length-extension-attack-asis-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
