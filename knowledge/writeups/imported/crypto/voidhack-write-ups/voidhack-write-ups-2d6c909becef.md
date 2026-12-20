# Aero CTF 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30743FD0CC527E52`
> Repository: VoidHack/write-ups
> Original path: Aero CTF 2019/crypto/pycryptor v2/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Aero%20CTF%202019/crypto/pycryptor%20v2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Aero CTF 2019
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Crypto | 500 | 1MiKHalyCH1 Description: Ещё одна реализация защиты наших чертежей. Опять на Python. На этот раз, нам сказали, что всё серьёзно. Another implementation of the protection of our drawings. Again in Python. This time, we were told that everything is serious.

## Concept

Category: | Points: | Writeup Author Crypto | 500 | 1MiKHalyCH1 Description: Ещё одна реализация защиты наших чертежей. Опять на Python. На этот раз, нам сказали, что всё серьёзно. Another implementation of the protection of our drawings. Again in Python. This time, we were told that everything is serious.

## Objective

Reproduce the documented solution for Aero CTF 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

This algo implementation looks really hard. Let's figure it out. 1) From Crc class we only need to know that calculated crc of block is 2 bytes long. 2) Key class is simple. It expands Your key to 32 bytes. But our key always is md5(input_key) - 16 bytes - 32 hex symbols. 3) Cipher class encrypts file this way: Splits the hole file into blocks 32 bytes long and exapands the last block with zero bytes. Splits each block into 2 subblocks 16 bytes length. For each block calculates 16 bytes long gam

Documented artifact:
### Key recovery
From `getGamma` function we can understand that we really use just first 16 bytes of the key.

We can unfold gamma like this:

**Expected:** Than it encrypts each subblock like this:
...
- So the encrypted block looks like this (where `||` is concatenation of bytes):
...
Beacuse of XOR we can move `key[i]` to the left part of equation and `enc[i]` to the right.

I assumed that the original image is in jpg format. So we know first 13 bytes of it. We can brute last 3 bytes to recover key.
...
And now we know that first 16 bytes of key are `"ed40f1e93ab22ea7"`.

Don't forget that last block padding are zeros. So we can recover key faster:

### exploitation: Solution (command 2)

This algo implementation looks really hard. Let's figure it out. 1) From Crc class we only need to know that calculated crc of block is 2 bytes long. 2) Key class is simple. It expands Your key to 32 bytes. But our key always is md5(input_key) - 16 bytes - 32 hex symbols. 3) Cipher class encrypts file this way: Splits the hole file into blocks 32 bytes long and exapands the last block with zero bytes. Splits each block into 2 subblocks 16 bytes length. For each block calculates 16 bytes long gam

Documented artifact:
### Gamma calculation
Now we know the key. We can precalculate all possible gammas because it depends on `p_16(crc(subblock))` (which is 2 bytes long) and `key`.

And because of right shifting of crc bytes each gamma can be calculated from 4 different crc's.

**Expected:** Than it encrypts each subblock like this:
...
- So the encrypted block looks like this (where `||` is concatenation of bytes):
...
Beacuse of XOR we can move `key[i]` to the left part of equation and `enc[i]` to the right.

I assumed that the original image is in jpg format. So we know first 13 bytes of it. We can brute last 3 bytes to recover key.
...
And now we know that first 16 bytes of key are `"ed40f1e93ab22ea7"`.

Don't forget that last block padding are zeros. So we can recover key faster:

### exploitation: Solution (command 3)

This algo implementation looks really hard. Let's figure it out. 1) From Crc class we only need to know that calculated crc of block is 2 bytes long. 2) Key class is simple. It expands Your key to 32 bytes. But our key always is md5(input_key) - 16 bytes - 32 hex symbols. 3) Cipher class encrypts file this way: Splits the hole file into blocks 32 bytes long and exapands the last block with zero bytes. Splits each block into 2 subblocks 16 bytes length. For each block calculates 16 bytes long gam

Documented artifact:
### Full decoding
Now we can recover all subblocks. 
Let's iterate through all gammas and XOR them with our encrypted subblock. If `crc(decrypted_subblock)` is one of 4 gamma crc's then our `decrypted_subblock` is one of possible candidates to be the real subblock. 

At this step we have some variants for first and for second subblock of full block. We can find the right one by calculating `crc(subblock_1 || sublock_2)` and compare it with `crc(real_block)`.

**Expected:** Than it encrypts each subblock like this:
...
- So the encrypted block looks like this (where `||` is concatenation of bytes):
...
Beacuse of XOR we can move `key[i]` to the left part of equation and `enc[i]` to the right.

I assumed that the original image is in jpg format. So we know first 13 bytes of it. We can brute last 3 bytes to recover key.
...
And now we know that first 16 bytes of key are `"ed40f1e93ab22ea7"`.

Don't forget that last block padding are zeros. So we can recover key faster:

## Source

- Repository: `VoidHack/write-ups`
- Path: `Aero CTF 2019/crypto/pycryptor v2/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Aero%20CTF%202019/crypto/pycryptor%20v2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
