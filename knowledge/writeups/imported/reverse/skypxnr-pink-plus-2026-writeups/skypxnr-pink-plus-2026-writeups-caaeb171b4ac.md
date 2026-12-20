# PINK+ TNS Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E73693D2F430A45`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: Reversing/TNS.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/Reversing/TNS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

TI-Nspire .tns documents are ZIP archives with custom signatures: the header starts with *TIMLP instead of PK\x03\x04, and the end-of-directory marker is TIPD instead of PK\x05\x06.

## Concept

TI-Nspire .tns documents are ZIP archives with custom signatures: the header starts with *TIMLP instead of PK\x03\x04, and the end-of-directory marker is TIPD instead of PK\x05\x06.

## Objective

Reproduce the documented solution for PINK+ TNS Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracting the Archive Contents
- Extracting the Archive Contents (command 2)
- Decoding the Ciphertext

## Tools

python

## Phases

### exfiltration: Extracting the Archive Contents

Inside the archives are Python scripts for the TI-Nspire Python app. lib_pink.tns contains lib_pink.py: pink.tns contains pink.py: The script maps each space-separated index in the ciphertext to a character in the 65-character alphabet.

```python
alphabet = "jXOsE_Q7YB32KVqRGFUx15IcltpCNg8{HMz49baWkiTud60vmhnLAoSZDyewr}PJf"

def get(list):
    if list == "alphabet":
        return alphabet
```

### exfiltration: Extracting the Archive Contents (command 2)

Inside the archives are Python scripts for the TI-Nspire Python app. lib_pink.tns contains lib_pink.py: pink.tns contains pink.py: The script maps each space-separated index in the ciphertext to a character in the 65-character alphabet.

```python
import lib_pink as pinkctf

e = pinkctf.get("alphabet")
c = "62 22 28 12 31 0 43 3 25 5 35 5 3 20 48 26 24 10 5 26 60 46 29 60 35 48 5 20 5 59 60 46 25 10 5 46 50 5 48 57 5 50 10 59 5 23 35 24 23 43 24 35 25 46 60 61"

if c == "":
    c = input("Ciphertext: ")

f = ""
for n in c.split():
    f += e[int(n)]

print(f)
```

### exploitation: Decoding the Ciphertext

Each index in c is looked up in alphabet:

```python
alphabet = "jXOsE_Q7YB32KVqRGFUx15IcltpCNg8{HMz49baWkiTud60vmhnLAoSZDyewr}PJf"
c = "62 22 28 12 31 0 43 3 25 5 35 5 3 20 48 26 24 10 5 26 60 46 29 60 35 48 5 20 5 59 60 46 25 10 5 46 50 5 48 57 5 50 10 59 5 23 35 24 23 43 24 35 25 46 60 61"

flag = "".join(alphabet[int(i)] for i in c.split())
print(flag)
```

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `Reversing/TNS.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/Reversing/TNS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
