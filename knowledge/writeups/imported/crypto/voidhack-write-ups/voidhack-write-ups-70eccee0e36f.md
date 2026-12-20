# Sharif CTF 8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2B0C1CE0569F921`
> Repository: VoidHack/write-ups
> Original path: SharifCTF 8/crypto/OSS/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/OSS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SharifCTF 8
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Crypto | 100 | MiKHalyCH Description: In this question, you are asked to generate an OSS (Ong-Schnorr-Shamir) signature on some message, given a pair of known signatures. Further description can be found here. You can verify the validity of your signature using this Python script locally, prior to submitting it here. Upon submitting a valid signature, you'll receive the flag.

## Concept

Category: | Points: | Writeup Author Crypto | 100 | MiKHalyCH Description: In this question, you are asked to generate an OSS (Ong-Schnorr-Shamir) signature on some message, given a pair of known signatures. Further description can be found here. You can verify the validity of your signature using this Python script locally, prior to submitting it here. Upon submitting a valid signature, you'll receive the flag.

## Objective

Reproduce the documented solution for Sharif CTF 8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We have m1 and m2, need to found m1 * m2 It means, that we can use Pollard’s Solution of OSS Equations (122 page)

```py
m = (m1*m2) % n
s1 = (x1*x2 + k*y1*y2) % n
s2 = (x1*y2 - x2*y1) % n

print(verify(public, m2, (s1, s2)))
```

## Source

- Repository: `VoidHack/write-ups`
- Path: `SharifCTF 8/crypto/OSS/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/OSS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
