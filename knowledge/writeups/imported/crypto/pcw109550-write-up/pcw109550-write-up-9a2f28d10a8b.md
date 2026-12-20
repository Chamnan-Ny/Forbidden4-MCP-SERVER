# choreography Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2CA68EB33469234`
> Repository: pcw109550/write-up
> Original path: 2022/PlaidCTF/choreography/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/PlaidCTF/choreography/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2022
**Difficulty:** 

## Description

Let's dance. nc choreography.chal.pwni.ng 1337 handout Solved after the CTF was ended.

## Concept

We have block cipher: encrypt1 and encrypt2. key and block size is 4 bytes. Let key = [k0, k1, k2, k3]. We can perform chosen ciphertext attack with QUERIES = 500 queries for each encryption. Our goal is to recover the key. The block cipher has the structure of generalized Feistel structure, with alternating key setting, having ROUNDS = 2 22 + 2 performed per each encryption. So large round numbers. The only attack I knew to apply in this tremendously large round setting was Slide Attack. The complexity of slide attack is independent of the number of rounds, and it exploits the fact of weak key structures in iterated-round block ciphers.

## Objective

Reproduce the documented solution for choreography Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Relation with `encrypt1` and `encrypt2
- Exploit Plan

## Tools

netcat, python, radare2

## Phases

### analysis: Relation with `encrypt1` and `encrypt2`

We can implement the decryption function decrypt1 of encrypt1 using encrypt2. So, we basically have a plaintext/ciphertext oracle with QUERIES = 500 queries. Proof:

```python
def encrypt1(k, plaintext):
    a,b,c,d = plaintext
    for i in range(ROUNDS):
        a ^= sbox[b ^ k[(2*i)&3]]
        c ^= sbox[d ^ k[(2*i+1)&3]]
        a,b,c,d = b,c,d,a
    return bytes([a,b,c,d])
 
 
def decrypt1(k, ciphertext):
    c,d,a,b = ciphertext
    c,d,a,b = encrypt2(k, bytes([a,b,c,d]))
    return bytes([a,b,c,d])
 
def encrypt2(k, plaintext):
    a,b,c,d = plaintext
    for i in range(ROUNDS)[::-1]:
        b,c,d,a = a,b,c,d
        c ^= sbox[d ^ k[(2*i)&3]]
        a ^= sbox[b ^ k[(2*i+1)&3]]
    return bytes([a,b,c,d])
 
 
key = os.urandom(4)
 
m1 = os.urandom(4)
c1 = encrypt1(key, m1)
m1_ = decrypt1(key, c1)
 
assert m1 == m1_
```

### exploitation: Exploit Plan

1. Generate 2 * QUERIES = 1000 data of the form [a, b, c, d]. b and d will be constants, to use the fact that they are preserved after sub rounds. All data must be unique. 2. Send QUERIES = 500 plaintext obtained from 1, and get ciphertext using encryption oracle. 3. Send QUERIES = 500 ciphertext obtained from 1, and get plaintext using decryption oracle. 4. Find candidate slide pairs. Let (A, B), (C, D) be two ciphertext/plaintext pairs. We can detect candidate slid pairs if A[1] == D[1], A[3]

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/PlaidCTF/choreography/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/PlaidCTF/choreography/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
