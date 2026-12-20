# cryptolocker Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73C2BF41A3A10508`
> Repository: pwning/public-writeup
> Original path: hacklu2016/crypto200-cryptolocker/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hacklu2016/crypto200-cryptolocker/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hacklu 2016
**Difficulty:** 

## Description

Adam Van Prooyen website For this challenge, we were given a simple file encrypting command line utility and an encrypted file. The utility takes a file and an eight character password and outputs an encrypted file. Usage: ./cryptolock.py file-you-want-to-encrypt password-to-use Using this password, it constructs 4 keys by sha256-ing 2 bytes of the password at a time: keys = [ # Four times 256 is 1024 Bit strength!! Unbreakable!! hashlib.sha256(user_input[0:2]).digest(), hashlib.sha256(user_input[2:4]).digest(), hashlib.sha256(user_input[4:6]).digest(), hashlib.sha256(user_input[6:8]).digest(), ] two = self.ciphers[1].encrypt(one) three = self.ciphers[2].encrypt(two) ciphertext = self.cipher

## Concept

Adam Van Prooyen website For this challenge, we were given a simple file encrypting command line utility and an encrypted file. The utility takes a file and an eight character password and outputs an encrypted file. Usage: ./cryptolock.py file-you-want-to-encrypt password-to-use Using this password, it constructs 4 keys by sha256-ing 2 bytes of the password at a time: keys = [ # Four times 256 is 1024 Bit strength!! Unbreakable!! hashlib.sha256(user_input[0:2]).digest(), hashlib.sha256(user_input[2:4]).digest(), hashlib.sha256(user_input[4:6]).digest(), hashlib.sha256(user_input[6:8]).digest(), ] two = self.ciphers[1].encrypt(one) three = self.ciphers[2].encrypt(two) ciphertext = self.cipher

## Objective

Reproduce the documented solution for cryptolocker Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- hack.lu 2016 – crypto200

## Tools

python, file

## Phases

### analysis: hack.lu 2016 – crypto200

Adam Van Prooyen website For this challenge, we were given a simple file encrypting command line utility and an encrypted file. The utility takes a file and an eight character password and outputs an encrypted file. Usage: ./cryptolock.py file-you-want-to-encrypt password-to-use Using this password, it constructs 4 keys by sha256-ing 2 bytes of the password at a time: keys = [ # Four times 256 is 1024 Bit strength!! Unbreakable!! hashlib.sha256(user_input[0:2]).digest(), hashlib.sha256(user_inpu

Documented artifact:
Since the "1024 bit" key is derived from eight bytes, the key is actually only 64 bits. Although a brute force attack on a 64 bit key is [possible](https://www.iacr.org/archive/ches2006/09/09.pdf), it is not feasible for the time or resources of a 24 hour CTF.

The vulnerability here is that the encrypt function pads the input before it runs the cipher using [PKCS#7](https://en.wikipedia.org/wiki/Padding_%28cryptography%29#PKCS7). With this specification, the last byte of each decrypted step should specify how much padding was added and all padding bytes should have the same value. 

This way, we can brute force two bytes of the password at a time by attempting to decrypt the ciphertext once and checking if the padding is valid. By chance, some padding is going to be valid even it is not the correct decryption. However, we know that the last three encryptions are on already padded data. Therefore, it will be padded to the block size (16 in this case). Since it is

**Expected:** To encrypt data, it repeatedly encrypts the data and writes the final output:
...
Opening the document shows the flag: "<REDACTED_FLAG>"

[cryptolocker.zip](cryptolocker.zip)  
[crack.py](crack.py)

## Source

- Repository: `pwning/public-writeup`
- Path: `hacklu2016/crypto200-cryptolocker/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hacklu2016/crypto200-cryptolocker/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
