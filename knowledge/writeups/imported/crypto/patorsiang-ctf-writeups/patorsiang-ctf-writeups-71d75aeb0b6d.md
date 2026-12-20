# EVEN RSA CAN BE BROKEN???

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F4649E65408A4F4`
> Repository: patorsiang/ctf-writeups
> Original path: practice/picogym/even-rsa-can-be-broken/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/picogym/even-rsa-can-be-broken/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoGym (picoCTF 2025)
**Difficulty:** 

## Description

The service prints textbook RSA output — no padding, e = 65537 — and challenges you to decrypt it "with just N & e": get_primes lives in an undisclosed setup.py — not provided. A live instance (nc verbal-sleep.picoctf.net 51977) hands you:

## Concept

The service prints textbook RSA output — no padding, e = 65537 — and challenges you to decrypt it "with just N & e": get_primes lives in an undisclosed setup.py — not provided. A live instance (nc verbal-sleep.picoctf.net 51977) hands you:

## Objective

Reproduce the documented solution for EVEN RSA CAN BE BROKEN??? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Problem Summary
- Key Idea

## Tools

netcat, python

## Phases

### analysis: Problem Summary

The service prints textbook RSA output — no padding, e = 65537 — and challenges you to decrypt it "with just N & e": get_primes lives in an undisclosed setup.py — not provided. A live instance (nc verbal-sleep.picoctf.net 51977) hands you:

```python
e = 65537

def gen_key(k):
    p, q = get_primes(k // 2)
    N = p * q
    d = inverse(e, (p - 1) * (q - 1))
    return ((N, e), d)

def encrypt(pubkey, m):
    N, e = pubkey
    return pow(bytes_to_long(m.encode('utf-8')), e, N)
```

**Expected:** N: 21633626737269615521951039144702251856228273557790311610823320576692637632787053852817547102650838958629568629728177764942082801438515481978557887242862578
e: 65537
cyphertext: 14199031501331299946574426394086541776318261200568907273343531853704473146121518433141531851128851636629077412296241554941489648851999973942131698168991625

### analysis: Key Idea

N is even. Checking N % 2 costs nothing and it's the whole challenge: a genuine RSA modulus is a product of two large *odd* primes and is therefore always odd. This one isn't, which means one of get_primes's two "primes" is literally 2 — the pun in the title ("EVEN RSA") is the vulnerability, not flavor text. Once one factor is public knowledge from parity alone, the rest is textbook RSA decryption, no factoring algorithm required:

Documented artifact:
p = 2,  q = N // 2
phi = (p - 1) * (q - 1) = q - 1
d = e^-1 mod phi
m = c^d mod N

## Lessons Learned

- Check the cheapest thing first. Parity is a one-character check
- A large, standard-looking e is not proof the scheme is sound.
- Read the title as a specification, again. "EVEN RSA CAN BE
- Test the exploit against a fresh instance of the bug, not just the

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/picogym/even-rsa-can-be-broken/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/picogym/even-rsa-can-be-broken/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
