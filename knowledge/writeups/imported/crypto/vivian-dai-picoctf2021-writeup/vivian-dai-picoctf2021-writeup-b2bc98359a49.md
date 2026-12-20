# New Vignere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9E23E19E12B86B2`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Cryptography/New Vignere/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/New%20Vignere/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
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

- Understanding the Code
- Solving

## Tools

python

## Phases

### analysis: Understanding the Code

Suggested to read the writeup for New Caesar first.* The code given is the same as New Caesar except for the restrictions on flag and key. The flag can only contain the characters in "abcdef0123456789" and the key needs to be in ALPHABET (letters from 'a' to 'p') and has a maximum length of 15.

```python
flag = "redacted"
assert all([c in "abcdef0123456789" for c in flag])

key = "redacted"
assert all([k in ALPHABET for k in key]) and len(key) < 15
```

### analysis: Solving

Because the flag is limited to a few characters, I ran "abcdef0123456789" in my code for New Caesar to get the value of b16. There I found that each character corresponded to two characters. This means that in g16, every other character is either a 'g' or a 'd'. In the original code, enc += shift(c, key[i % len(key)]), which means that the values of key are looped through to get the values of enc. This means that there will be a pattern in the key every len(key) values in enc. I decided to try m

```python
enc ="bkglibgkhghkijphhhejggikgjkbhefgpienefjdioghhchffhmmhhbjgclpjfkp"
ALPHABET = string.ascii_lowercase[:16] 
key = "oedcfjdbe"
b16 = ""

loop =0
for i in enc:
    k = ALPHABET.index(key[loop % len(key)])
    loop = loop + 1
    index = ALPHABET.index(i)
    if(k <= index):
        b16+=chr(index -k+97)
    elif (k <= index + 16):
        b16+=chr(index +16-k+97)
```

**Expected:** gb - a      gc - b      gd - c      ge - d      gf - e      gg - f
da - 0      db - 1      dc - 2      dd - 3      de - 4      df - 5
dg - 6      dh - 7      di - 8      dj - 9

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Cryptography/New Vignere/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/New%20Vignere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
