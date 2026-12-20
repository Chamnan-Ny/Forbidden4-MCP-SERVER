# CTF Crypto - Modern Cipher Attacks (Continued) - PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8ADBF9BD560B72F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#pbkdf2-pre-hash-bypass-for-long-passwords-backdoorctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Mindblown): PBKDF2 (and HMAC generally) pre-hashes passwords longer than the hash block size (64 bytes for SHA-1/SHA-256). If the target password exceeds 64 bytes, PBKDF2(password) equals PBKDF2(SHA1(password)), enabling authentication with the hash instead of the original password.

## Concept

Apply the documented PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Mindblown): PBKDF2 (and HMAC generally) pre-hashes passwords longer than the hash block size (64 bytes for SHA-1/SHA-256). If the target password exceeds 64 bytes, PBKDF2(password
- PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016)

## Tools

python

## Phases

### analysis: Recognize PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016)

(Mindblown): PBKDF2 (and HMAC generally) pre-hashes passwords longer than the hash block size (64 bytes for SHA-1/SHA-256). If the target password exceeds 64 bytes, PBKDF2(password) equals PBKDF2(SHA1(password)), enabling authentication with the hash instead of the original password.

### exploitation: PBKDF2 Pre-Hash Bypass for Long Passwords (BackdoorCTF 2016)

Apply the documented pbkdf2 pre-hash bypass for long passwords (backdoorctf 2016) technique with challenge-specific parameters and inspect the result.

```python
import hashlib

original_password = "complexPasswordWhichContainsManyCharactersWithRandomSuffixeghjrjg"
# len > 64, so HMAC pre-hashes it
equivalent = hashlib.sha1(original_password.encode()).digest()
# Login with equivalent — PBKDF2 produces the same derived key
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#pbkdf2-pre-hash-bypass-for-long-passwords-backdoorctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
