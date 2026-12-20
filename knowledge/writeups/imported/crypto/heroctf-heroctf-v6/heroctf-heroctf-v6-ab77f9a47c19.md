# State

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C71F96BDAB9B25D`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Crypto/State/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/State/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Could you decrypt the flag without the key ? Probably not. Could you decrypt the flag with the stack ? Maaaaaaaybe ... No the key isn't in the stack, what did you expect ? Format : <REDACTED_FLAG> Author : Alol

## Concept

Could you decrypt the flag without the key ? Probably not. Could you decrypt the flag with the stack ? Maaaaaaaybe ... No the key isn't in the stack, what did you expect ? Format : <REDACTED_FLAG> Author : Alol

## Objective

Reproduce the documented solution for State and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Tools

python, file

## Phases

### analysis: Write Up

The binary reads the flag file, encrypts the flag with a 16 byte random key with RC4 and prints it to the screen. The key and flag are both stored on the heap (which we don't have) but the internal state of the RC4 algorithm isn't, it's stored on the stack. The internal state of an RC4 algorithm is a 256 byte array of (randomly ordered) unique bytes, we can use the fact that this pattern has a very low probability of appearing to search for it in the stack. To optimise the search we can use a "s

**Expected:** import subprocess
import sys
import re

CIPHERTEXT = bytes.fromhex(
    "ed8cad8dd3853655e490988aedab6e07332aafb1995fe529f6f0d89b82fe"
)

class RC4:
    def __init__(self, key: bytes) -> None:
        self.S = list(range(256))
        j = 0
        for i in range(256):
            j = (j + self.S[i] + key[i % len(key)]) % 256
            self.S[i], self.S[j] = self.S[j], self.S[i]

    def PRGA(self) -> int:
        i = 0
        j = 0
        while True:
            i = (i + 1) % 256
            j = (j + self.S[i]) % 256

            self.S[i], self.S[j] = self.S[j], self.S[i]
            K = self.S[(self.S[i] + self.S[j]) % 256]
            yield K

    def encrypt(self, plaintext: bytes) -> bytes:
        keystream = self.PRGA()
        return bytes(bytearray([c ^ next(keystream) for c in plaintext]))

def false_positive(b: list) -> bool:
    """
    Counts the number of times sequential items in a list go from increasing to
    decreasing (and vice-versa). Kind of like if the inp

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Crypto/State/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/State/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
