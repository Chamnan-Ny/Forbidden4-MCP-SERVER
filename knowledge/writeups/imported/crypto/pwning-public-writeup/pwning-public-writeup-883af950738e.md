# twin d

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D44012A31BFEF535`
> Repository: pwning/public-writeup
> Original path: twctf2020/twin-d/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/twin-d/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

We are given some Ruby code and an output file that contains some RSA parameters/ciphertext. We can use this to find a possible private key and decrypt the ciphertext to get the flag: <REDACTED_FLAG>

## Concept

We are given some Ruby code and an output file that contains some RSA parameters/ciphertext. We can use this to find a possible private key and decrypt the ciphertext to get the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for twin d and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
e1 = OpenSSL::BN.new(d).mod_inverse(OpenSSL::BN.new((p - 1) * (q - 1))).to_i
e2 = OpenSSL::BN.new(d + 2).mod_inverse(OpenSSL::BN.new((p - 1) * (q - 1))).to_i

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
d = e1^-1 (mod phiN)
d+2 = e2^-1 (mod phiN)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
e2^-1 - e1^1 = 2 (mod phiN)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
e1 - e2 = 2*e1*e2 (mod phiN)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
2*e1*e2 -e1 + e2 = 0 (mod phiN)

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/twin-d/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/twin-d/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
