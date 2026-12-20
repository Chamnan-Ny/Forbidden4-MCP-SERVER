# New Vignere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EF67EC720E6DF32`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/New_Vignere.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/New_Vignere.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

Another slight twist on a classic, see if you can recover the flag. (Wrap with <REDACTED_FLAG>

## Concept

Another slight twist on a classic, see if you can recover the flag. (Wrap with <REDACTED_FLAG>

## Objective

Reproduce the documented solution for New Vignere and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, file

## Phases

### exploitation: Solution

This is the follow-up for New Caesar. Basically it's a Vigenère cipher applied on the New Caesar scheme. We've already implemented the following functions for the previous challenge: To them, we add the following logic: So what's going on here? We don't know the key length so we must try all possible key lengths (we ignore a length of 1 since that would just be a Caesar Cipher). For a given key length of k, we create an array of k elements where the element at index i is a string of every k-th l

```python
import string

LOWERCASE_OFFSET = ord("a")
ALPHABET = string.ascii_lowercase[:16]

def b16_decode(enc):
    plain = ""
    for c1, c2 in zip(enc[0::2], enc[1::2]):
        n1 = "{0:04b}".format(ALPHABET.index(c1))
        n2 = "{0:04b}".format(ALPHABET.index(c2))
        binary = int(n1 + n2, 2)
        plain += chr(binary)
    return plain

def unshift(c, k):
    t1 = ord(c) - LOWERCASE_OFFSET
    t2 = ord(k) - LOWERCASE_OFFSET
    return ALPHABET[(t1 - t2) % len(ALPHABET)]

def decrypt(enc, key):
    dec = ""
    for i, c in enumerate(enc):
        dec += unshift(c, key[i % len(key)])
    return dec
```

**Expected:** ['ebheedeh', 'pjijjmp', 'dbdedcd', 'fhjedhh', 'gbgcgbd', 'lpkmmmm', 'kihjhih', 'fcffpfb', 'nonnnna']
...
bf = [
    ['ebheedeh', 'dagddcdg', 'gdjggfgj', 'fciffefi'], 
    ['jdcddgj', 'icbccfi', 'hbabbeh'], 
    ['dbdedcd', 'cacdcbc', 'igijihi', 'hfhihgh', 'geghgfg', 'fdfgfef', 'ecefede'], 
    ['fhjedhh', 'egidcgg', 'dfhcbff', 'cegbaee'], 
    ['gbgcgbd', 'fafbfac', 'jejfjeg', 'idieidf', 'hchdhce'], 
    ['fjegggg', 'eidffff', 'dhceeee', 'cgbdddd', 'bfacccc'], 
    ['jhgighg', 'igfhfgf', 'hfegefe', 'gedfded', 'fdcecdc', 'ecbdbcb', 'dbacaba'], 
    ['jgjjdjf', 'ifiicie', 'hehhbhd', 'gdggagc'], 
    ['ghggggj', 'fgffffi', 'efeeeeh', 'deddddg', 'cdccccf', 'bcbbbbe', 'abaaaad']
]

### exploitation: Solution (command 2)

This is the follow-up for New Caesar. Basically it's a Vigenère cipher applied on the New Caesar scheme. We've already implemented the following functions for the previous challenge: To them, we add the following logic: So what's going on here? We don't know the key length so we must try all possible key lengths (we ignore a length of 1 since that would just be a Caesar Cipher). For a given key length of k, we create an array of k elements where the element at index i is a string of every k-th l

```bash
from itertools import product, zip_longest

FLAG_CHARS = "abcdef0123456789"

encrypted = "epdfglkfnbjbhbpicohidjgkhfnejeecmjfnejddgmhpndmchbmifnepdhdmhbah"

good_letters = set(b16_encode("abcdef0123456789"))

for key_len in range(2, 15):
    print("Testing key length: {}".format(key_len))
    parts = [None] * key_len
    for i in range(key_len):
        parts[i] = encrypted[i::key_len]

    bf = []

    for i, part in enumerate(parts):
        bf.append([])
        for key in ALPHABET:
            decrypted = decrypt(part, key)
            if all(c in good_letters for c in decrypted):
                bf[i].append(decrypted)

    print("")

    if any(len(b) == 0 for b in bf):
        continue

    for prod in product(*bf):
        decrypted = ""
        for zipped in zip_longest(*prod):
            decrypted += "".join(filter(None, zipped))
        decoded = b16_decode(decrypted)
        if all(c in FLAG_CHARS for c in decoded):
            print(decoded)
```

**Expected:** ['ebheedeh', 'pjijjmp', 'dbdedcd', 'fhjedhh', 'gbgcgbd', 'lpkmmmm', 'kihjhih', 'fcffpfb', 'nonnnna']
...
bf = [
    ['ebheedeh', 'dagddcdg', 'gdjggfgj', 'fciffefi'], 
    ['jdcddgj', 'icbccfi', 'hbabbeh'], 
    ['dbdedcd', 'cacdcbc', 'igijihi', 'hfhihgh', 'geghgfg', 'fdfgfef', 'ecefede'], 
    ['fhjedhh', 'egidcgg', 'dfhcbff', 'cegbaee'], 
    ['gbgcgbd', 'fafbfac', 'jejfjeg', 'idieidf', 'hchdhce'], 
    ['fjegggg', 'eidffff', 'dhceeee', 'cgbdddd', 'bfacccc'], 
    ['jhgighg', 'igfhfgf', 'hfegefe', 'gedfded', 'fdcecdc', 'ecbdbcb', 'dbacaba'], 
    ['jgjjdjf', 'ifiicie', 'hehhbhd', 'gdggagc'], 
    ['ghggggj', 'fgffffi', 'efeeeeh', 'deddddg', 'cdccccf', 'bcbbbbe', 'abaaaad']
]

### exploitation: Solution (command 3)

This is the follow-up for New Caesar. Basically it's a Vigenère cipher applied on the New Caesar scheme. We've already implemented the following functions for the previous challenge: To them, we add the following logic: So what's going on here? We don't know the key length so we must try all possible key lengths (we ignore a length of 1 since that would just be a Caesar Cipher). For a given key length of k, we create an array of k elements where the element at index i is a string of every k-th l

```python
prod = ('ebheedeh', 'jdcddgj', 'dbdedcd', 'fhjedhh', 'gbgcgbd', 'fjegggg', 'jhgighg', 'jgjjdjf', 'ghggggj')
decrypted = 'ejdfgfjjgbdbhbjhghhcdjgegjgedeecgijgedddgggdgdgchbghjgejdhdggfjh'
```

**Expected:** ['ebheedeh', 'pjijjmp', 'dbdedcd', 'fhjedhh', 'gbgcgbd', 'lpkmmmm', 'kihjhih', 'fcffpfb', 'nonnnna']
...
bf = [
    ['ebheedeh', 'dagddcdg', 'gdjggfgj', 'fciffefi'], 
    ['jdcddgj', 'icbccfi', 'hbabbeh'], 
    ['dbdedcd', 'cacdcbc', 'igijihi', 'hfhihgh', 'geghgfg', 'fdfgfef', 'ecefede'], 
    ['fhjedhh', 'egidcgg', 'dfhcbff', 'cegbaee'], 
    ['gbgcgbd', 'fafbfac', 'jejfjeg', 'idieidf', 'hchdhce'], 
    ['fjegggg', 'eidffff', 'dhceeee', 'cgbdddd', 'bfacccc'], 
    ['jhgighg', 'igfhfgf', 'hfegefe', 'gedfded', 'fdcecdc', 'ecbdbcb', 'dbacaba'], 
    ['jgjjdjf', 'ifiicie', 'hehhbhd', 'gdggagc'], 
    ['ghggggj', 'fgffffi', 'efeeeeh', 'deddddg', 'cdccccf', 'bcbbbbe', 'abaaaad']
]

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/New_Vignere.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/New_Vignere.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
