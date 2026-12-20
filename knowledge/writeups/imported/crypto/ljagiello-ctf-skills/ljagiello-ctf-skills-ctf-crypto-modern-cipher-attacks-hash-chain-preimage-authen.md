# CTF Crypto - Modern Cipher Attacks - Hash Chain Preimage Authentication Bypass (picoCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3F9143C5CFAA3A7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#hash-chain-preimage-authentication-bypass-picoctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(hash_chain): Server authenticates the Nth challenge by asking for hash^(N-1)(seed) given hash^N(seed). The seed is derivable from public user data (e.g., md5(username)), so any attacker can precompute the whole chain from the start and answer any step.

## Concept

Apply the documented Hash Chain Preimage Authentication Bypass (picoCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hash Chain Preimage Authentication Bypass (picoCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (hash_chain): Server authenticates the Nth challenge by asking for hash^(N-1)(seed) given hash^N(seed). The seed is derivable from public user data (e.g., md5(username)), so any at
- Hash Chain Preimage Authentication Bypass (picoCTF 2017)

## Tools

python

## Phases

### analysis: Recognize Hash Chain Preimage Authentication Bypass (picoCTF 2017)

(hash_chain): Server authenticates the Nth challenge by asking for hash^(N-1)(seed) given hash^N(seed). The seed is derivable from public user data (e.g., md5(username)), so any attacker can precompute the whole chain from the start and answer any step.

### exploitation: Hash Chain Preimage Authentication Bypass (picoCTF 2017)

Apply the documented hash chain preimage authentication bypass (picoctf 2017) technique with challenge-specific parameters and inspect the result.

```python
import hashlib

def H(x): return hashlib.md5(x).digest()

seed = H(username.encode())        # public-derived seed
chain = [seed]
for _ in range(TARGET_N + 1):
    chain.append(H(chain[-1]))

# Server sends chain[N]; answer with chain[N-1]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#hash-chain-preimage-authentication-bypass-picoctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
