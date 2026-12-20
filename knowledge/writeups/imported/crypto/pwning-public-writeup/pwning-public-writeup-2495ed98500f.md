# Lost Decryption Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-457ABC9A74EA4633`
> Repository: pwning/public-writeup
> Original path: secconquals2016/cryptrev200-lost-decryption/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/secconquals2016/cryptrev200-lost-decryption/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Secconquals 2016
**Difficulty:** 

## Description

Adam Van Prooyen website I created my own cipher and encrypted the very important file. However, I lost the decryption program because of file system error, so now I cannot read the file. Please help me This challenge included a cipher binary, libencrypt.so, key.bin, and flag.enc. I thought this challenge was really fun because it mixed reverse engineering and basic block cryptography. The first thing I did was to try and run it to see what it did. Unfortunately, the binary is missing the libdecrypt.so, so I was unable to get it running properly. Static analysis it is!

## Concept

Adam Van Prooyen website I created my own cipher and encrypted the very important file. However, I lost the decryption program because of file system error, so now I cannot read the file. Please help me This challenge included a cipher binary, libencrypt.so, key.bin, and flag.enc. I thought this challenge was really fun because it mixed reverse engineering and basic block cryptography. The first thing I did was to try and run it to see what it did. Unfortunately, the binary is missing the libdecrypt.so, so I was unable to get it running properly. Static analysis it is!

## Objective

Reproduce the documented solution for Lost Decryption Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decryption

## Tools

python, file

## Phases

### exploitation: Decryption

Now that I had identified the encryption scheme, I needed to implement the decryption algorithm. For this, I was going to need to be able to call f and there is no way I was going to reimplement it by hand. Since Python ctypes was giving me a hard time, I just decided to just mmap libencrypt.so into a C program and call f directly. This ended up working better than I expected and I am probably going to use this technique more in the future. fd = open("libencrypt.so", O_RDWR); fstat(fd, &st); lib

**Expected:** Because decryption requires the key schedule to be applied in reverse order, I needed to start the feistel network with the last key. Since there is no way to generate the last sub-key on the spot or generate a previous key, I calculated all sub-keys at once and stored them in reverse order:
...
Now that I had the decryption key schedule and the ciphertext, I just needed to run through the feistel network on a 16 byte piece of the ciphertext:
...
Running the decrypt function on the whole ciphertext yields the flag:
...
> Flag: <REDACTED_FLAG>

## Downloads
[lost.c](lost.c)  
[lost_decryption.zip](lost_decryption.zip)

## Source

- Repository: `pwning/public-writeup`
- Path: `secconquals2016/cryptrev200-lost-decryption/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/secconquals2016/cryptrev200-lost-decryption/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
