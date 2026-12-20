# Hash-ish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BE90E6677C6909B`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Crypto/Hashish.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Hashish.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

The objective is to find a second preimage for the Python hash function of the form (x,y) where x and y are integers. I have found a link towards the implementation of the hash function: Hash of a tuple in Python. Moreover, we found out that for small enough integers (especially for numbers having the size of a hash), hash(x) = x (except for -1).

## Concept

Reproduce the documented solution for Hash-ish and recover the flag.

## Objective

Reproduce the documented solution for Hash-ish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

I'm lazy, so I just recoded the function in C, then choose randomly the first number of the tuple and compute the second, until they both have the correct size (less than 30 bits) so their hash is equal to the number itself. Here is the code:

```c
#include
#include

typedef size_t Py_uhash_t;
typedef ssize_t Py_hash_t;
#define _PyHASH_XXPRIME_1 ((Py_uhash_t)11400714785074694791ULL)
#define _PyHASH_XXPRIME_2 ((Py_uhash_t)14029467366897019727ULL)
#define _PyHASH_XXPRIME_5 ((Py_uhash_t)2870177450012600261ULL)
#define _PyHASH_XXROTATE(x) ((x > 33))  /* Rotate left 31 bits */
#define _PyHASH_ZZROTATE(x) ((x >> 31) | (x  (long)1 << 60 || z < -(long)1 << 62) {
        r = (rand() % ((long)1 << 60));
        z = invert(h, r);
    }
    printf("(%ld,%ld)\n", z,r);
    return 0;
}
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Crypto/Hashish.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Hashish.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
