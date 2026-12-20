# backdoor CTF 2015: RSALOT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B25095D7D0260B1`
> Repository: ctfs/write-ups-2015
> Original path: backdoor-ctf-2015/crypto/rsalot/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/crypto/rsalot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Backdoor CTF 2015
**Difficulty:** 

## Description

Category: Crypto Points: 250 Author: Abhishek Das Difficulty: TODO Solves: 31 Description: The flag is encrypted using a system that makes use of prime factorization of large numbers. Decrypt the flag from this.

## Concept

Category: Crypto Points: 250 Author: Abhishek Das Difficulty: TODO Solves: 31 Description: The flag is encrypted using a system that makes use of prime factorization of large numbers. Decrypt the flag from this.

## Objective

Reproduce the documented solution for backdoor CTF 2015: RSALOT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, openssl

## Phases

### analysis: Write-up

by polym We are given 100 public keys with the names 1.pem-100.pem, as well as a flag.enc that contains our base64 encoded ciphertext. After understanding what RSA does, e.g. with this nice quick overview containing all basic mathematical concepts needed to understand RSA as well as an explaination of RSA by example. We need to understand following: A public key is composed of the pair (n,e) - the modulus n and the public exponent e A private key is composed of the pair (n,d) - the modulus n and

```bash
python rsatool.py -p 168736462866079204789584058199620418225526506348478399447895958829038354002285480486576728303147995561507709511105490546002439968559726489519296139857978907240880718150991015966920369123795034196767754935707681686046233424449917085120027639055362329862072939086970892956139024391556483288415208981014264336691 -q 139208418683860744636489594107518498051692876942105482068436575406002091300025595750940476658875774324613311765708231971440632450100860632595797604226237831396754383891914573698131769762436941837224713009721577421233571830899874638297795728204831707647487557389464078420524002550428515370686466308350190419191 -o private.pem
```

### analysis: Write-up (command 2)

by polym We are given 100 public keys with the names 1.pem-100.pem, as well as a flag.enc that contains our base64 encoded ciphertext. After understanding what RSA does, e.g. with this nice quick overview containing all basic mathematical concepts needed to understand RSA as well as an explaination of RSA by example. We need to understand following: A public key is composed of the pair (n,e) - the modulus n and the public exponent e A private key is composed of the pair (n,d) - the modulus n and

```bash
python decrypt.py
the_flag_is_b7[...]
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `backdoor-ctf-2015/crypto/rsalot/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/crypto/rsalot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
