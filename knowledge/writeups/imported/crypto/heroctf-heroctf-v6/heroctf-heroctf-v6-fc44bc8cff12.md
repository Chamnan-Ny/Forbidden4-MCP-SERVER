# Paranoia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76C8F48CB2C6E762`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Crypto/Paranoia/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/Paranoia/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

I always feel that somebody's watching me And I have *found a way to keep my* privacy (oh, oh) Format : <REDACTED_FLAG> Author : Alol

## Concept

I always feel that somebody's watching me And I have *found a way to keep my* privacy (oh, oh) Format : <REDACTED_FLAG> Author : Alol

## Objective

Reproduce the documented solution for Paranoia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python

## Phases

### analysis: Write up

At a glance, it seems that the only way to recover the flag is to bruteforce the missing key parts, which would take longer than the duration of the CTF without a significant cost investment. The trick is to notice that the encryption function can be divided into the AES part and the SM4 part. They could be individually bruteforced because they use 24 bit keys but since they're chained together it's as if the keys combined into a 48 bit key. The Meet in the Middle algorithm is perfect for this u

**Expected:** from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from collections import OrderedDict
from tqdm import tqdm, trange
import sys
import os

pt_banner = b"I don't trust governments, thankfully I've found smart a way to keep my data secure."
ct_banner = b"\xd5\xae\x14\x9de\x86\x15\x88\xe0\xdc\xc7\<REDACTED_FLAG>\x92O\xa6\x04\x92\x88"
enc_flag = b"\xaf\xe0\xb8h=_\xb0\xfbJ0\xe6l\x8c\xf2\xad\x14\xee\xccw\xe9\xff\xaa\xb2\xe9c\xa4\xa0\x95\x81\xb8\x03\x93\x7fg\x00v\xde\xba\xfe\xb92\x04\xed\xc4\xc7\x08\x8c\x96C\x97\x07\x1b\xe8~':\x91\x08\xcf\x9e\x81\x0b\x9b\x15"
k0 = b'C\xb0\xc0f\xf3\xa8\n\xff\x8e\x96g\x03"'
k1 = b"Q\x95\x8b@\xfbf\xba_\x9e\x84\xba\x1a7"

def encrypt_AES(data: bytes, key: bytes) -> bytes:
    cipher = Cipher(algorithms.AES(key), modes.E

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Crypto/Paranoia/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/Paranoia/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
