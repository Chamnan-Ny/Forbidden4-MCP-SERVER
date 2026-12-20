# b00tl3gRSA3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5626195FAE54C2FE`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/b00tl3gRSA3.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/b00tl3gRSA3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

This challenge is similar to last year's Super Safe RSA 3. Last year we used an online service to factorize n, and had to copy the result manually to our script. This year we'll provide a fully automated solution (using either the FactorDB Python API or YAFU). Output: Note: The prebuilt YAFU crashed with a Segmentation Fault on my machine (Kali), so I used a version compiled from the sources. Applied the following patch to factor_common.c in order to have YAFU reach a deeper refactor depth (I suppose the alternative is to call the program recursively for each number that couldn't be factorized to primes within 3 levels):

## Concept

This challenge is similar to last year's Super Safe RSA 3. Last year we used an online service to factorize n, and had to copy the result manually to our script. This year we'll provide a fully automated solution (using either the FactorDB Python API or YAFU). Output: Note: The prebuilt YAFU crashed with a Segmentation Fault on my machine (Kali), so I used a version compiled from the sources. Applied the following patch to factor_common.c in order to have YAFU reach a deeper refactor depth (I suppose the alternative is to call the program recursively for each number that couldn't be factorized to primes within 3 levels):

## Objective

Reproduce the documented solution for b00tl3gRSA3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

python, pwntools, gmpy2

## Phases

### exploitation: Solution:

This challenge is similar to last year's Super Safe RSA 3. Last year we used an online service to factorize n, and had to copy the result manually to our script. This year we'll provide a fully automated solution (using either the FactorDB Python API or YAFU). Output: Note: The prebuilt YAFU crashed with a Segmentation Fault on my machine (Kali), so I used a version compiled from the sources. Applied the following patch to factor_common.c in order to have YAFU reach a deeper refactor depth (I su

Documented artifact:
1158c1158
refactor_depth > 20)
---
> 					if (fobj->refactor_depth > 3)

**Expected:** from pwn import *
import functools
import gmpy2
import re

class FactorizationWrapper(object):

    def __init__(self, verbose = False):
        self.verbose = verbose
        self.factor_functions = []

    def _print(self, msg):
        if self.verbose:
            print msg

    @classmethod
    def _factordb_factor_list(cls, num):
        from factordb.factordb import FactorDB

        f = FactorDB(num)
        if f.connect().status_code != 200:
            raise Exception("Can't connect")
        status = f.get_status()
        if status == 'C':
            raise Exception("Composite, no factors known")
        elif status == 'P' or status == 'Prp':
            raise Exception("Prime or probably prime")
        elif status == 'CF':
            raise Exception("Composite, factors known")
        elif status == 'FF':
            # Composite, fully factored
            result = f.get_factor_list()
            return result
        else:
            raise Exception("Unexpected status:
...
root@kali:/media/sf_CTFs/pico/b00tl3gRSA3# python solve.py
[+] Opening connection to 2019shell1.picoctf.com on port 45122: Done
[+] Receiving all data: Done (703B)
[*] Closed connection to 2019sh

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/b00tl3gRSA3.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/b00tl3gRSA3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
