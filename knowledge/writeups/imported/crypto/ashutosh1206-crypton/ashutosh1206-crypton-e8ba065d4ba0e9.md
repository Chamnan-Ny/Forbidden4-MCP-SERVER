# CTR Bit Flipping Attack - Exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62918E14A1FCCDEE`
> Repository: ashutosh1206/Crypton
> Original path: Block-Cipher/Attack-CTR-Bit-Flipping/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/Attack-CTR-Bit-Flipping/README.md#exploit
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Suppose we want to login as "admin=true" but the server flips = to ? before generating the cookie, so we would be able to login only as "admin?true" (Remember that we can login using the cookie, which is the ciphertext, and the server has generated ciphertext for admin?true and not admin=true). We need our username to be "admin=true" to get admin privileges. I would suggest you read the blog for CBC Bit Flipping attack here before moving onto Bit Flipping Attack for CTR mode. This attack for CTR is easier than one in CBC. If we closely look at decryption function in CTR mode below:

## Concept

Suppose we want to login as "admin=true" but the server flips = to ? before generating the cookie, so we would be able to login only as "admin?true" (Remember that we can login using the cookie, which is the ciphertext, and the server has generated ciphertext for admin?true and not admin=true). We need our username to be "admin=true" to get admin privileges. I would suggest you read the blog for CBC Bit Flipping attack here before moving onto Bit Flipping Attack for CTR mode. This attack for CTR is easier than one in CBC. If we closely look at decryption function in CTR mode below:

## Objective

Apply the documented Exploit technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Suppose we want to login as "admin=true" but the server flips = to ? before generating the cookie, so we would be able to login only as "admin?true" (Remember that we can login usi
- Exploit

## Phases

### analysis: Recognize Exploit

Suppose we want to login as "admin=true" but the server flips = to ? before generating the cookie, so we would be able to login only as "admin?true" (Remember that we can login using the cookie, which is the ciphertext, and the server has generated ciphertext for admin?true and not admin=true). We need our username to be "admin=true" to get admin privileges. I would suggest you read the blog for CBC Bit Flipping attack here before moving onto Bit Flipping Attack for CTR mode. This attack for CTR is easier than one in CBC. If we closely look at decryption function in CTR mode below:

### exploitation: Exploit

Apply the documented exploit technique with challenge-specific parameters and inspect the result.

Documented artifact:
C = E(nonce + counter) xor P
    For the nth byte of the block we can write:
    C[n] = E(nonce + counter)[n] xor P[n]
    E(nonce + counter)[n] = C[n] xor P[n]    ----> This is constant even if we flip/change some characters of C, look at the decryption oracle again
    E(nonce + counter)[n] = C[n] xor PF[n]   ----> PF because we want it to be a fixed plaintext block (reason above) 
    Therefore we can write,
    C[n] = C[n] xor PF[n] xor PD[n]    ----> PD is the value of plaintext desired

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Block-Cipher/Attack-CTR-Bit-Flipping/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/Attack-CTR-Bit-Flipping/README.md#exploit
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/Attack-CTR-Bit-Flipping/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
