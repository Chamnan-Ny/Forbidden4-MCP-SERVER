# Kaspersky Labs Industrial CTF Quals 2017 – Security Cameras - Crypto - 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3FB028A7FF92EE7`
> Repository: url/codehead-co-uk-65b7248d80
> Original path: https://codehead.co.uk/klctf2017-securecam/
> Source: https://codehead.co.uk/klctf2017-securecam/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Klctf 2017 Securecam.html
**Difficulty:** 

## Description

The smart home system has the function of remote monitoring of what is happening in the home and every few minutes sends pictures of the surveillance cameras to the owner of the house. You successfully intercepted the network traffic of this system, however, its creators took care of the security of their users data and encrypted the pictures. Decrypt the provided image and you will find the flag. SECRET_ENCRYPTED.PNG

## Concept

The smart home system has the function of remote monitoring of what is happening in the home and every few minutes sends pictures of the surveillance cameras to the owner of the house. You successfully intercepted the network traffic of this system, however, its creators took care of the security of their users data and encrypted the pictures. Decrypt the provided image and you will find the flag. SECRET_ENCRYPTED.PNG

## Objective

Reproduce the documented solution for Kaspersky Labs Industrial CTF Quals 2017 – Security Cameras - Crypto - 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

We’re told that this is a PNG file. It isn’t recognised by viewer utilities so we’re probably dealing with full file encryption. Most encryption schemes use an XOR operation on the source data with a key made up from a fixed block or deterministic stream of data. In order to break the encryption, we need to recover that key. A nice property of XOR is that if A XOR B = C. Then C XOR B = A and C XOR A = B. So if we have any two of the values, we can calculate the third. We have the ciphertext of t

**Expected:** 0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a
...
klctf $ xxd -g 1 secret_encrypted.png | head -n 1
0000000: 76 af b1 b8 f2 f5 e5 f5 ff ff ff f2 b6 b7 bb ad  v...............

klctf $ python
Python 2.7.12 (default, Jun 29 2016, 14:05:02)
>>> hex(0x76 ^ 0x89)
'0xff'
>>> hex(0xaf ^ 0x50)
'0xff'
>>> hex(0xb1 ^ 0x4e)
'0xff'

## Source

- Repository: `url/codehead-co-uk-65b7248d80`
- Path: `https://codehead.co.uk/klctf2017-securecam/`
- Commit: ``
- URL: https://codehead.co.uk/klctf2017-securecam/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
