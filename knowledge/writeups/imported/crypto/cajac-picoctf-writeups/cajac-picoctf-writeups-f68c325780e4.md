# C3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD360E8E8988A290`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Cryptography/C3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Cryptography/C3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/407

## Concept

The given ciphertext contains the following: And the python source code looks like this (with added line breaks for readability) From the code we can see that the encryption is a combination of two cyclic lookup tables of length 40. To decrypt we need to perform the operations in the reverse order.

## Objective

Reproduce the documented solution for C3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analysis of the given files
- Analysis of the given files (command 2)
- First stage decoding

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/407

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2024, Cryptography, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MATT SUPERDOCK
 
Description:
This is the Custom Cyclical Cipher!

Download the ciphertext here.
Download the encoder here.

Enclose the flag in our wrapper for submission. 
If the flag was "example" you would submit "<REDACTED_FLAG>".

Hints:
1. Modern crypto schemes don't depend on the encoder to be secret, but this one does.

### analysis: Analysis of the given files

The given ciphertext contains the following: And the python source code looks like this (with added line breaks for readability) From the code we can see that the encryption is a combination of two cyclic lookup tables of length 40. To decrypt we need to perform the operations in the reverse order.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/C3]
└─$ cat ciphertext
DLSeGAGDgBNJDQJDCFSFnRBIDjgHoDFCFtHDgJpiHtGDmMAQFnRBJKkBAsTMrsPSDDnEFCFtIbEDtDCIbFCFtHTJDKerFldbFObFCFtLBFkBAAAPFnRBJGEkerFlcPgKkImHnIlATJDKbTbFOkdNnsgbnJRMFnRBNAFkBAAAbrcbTKAkOgFpOgFpOpkBAAAAAAAiClFGIPFnRBaKliCgClFGtIBAAAAAAAOgGEkImHnIl
```

### analysis: Analysis of the given files (command 2)

The given ciphertext contains the following: And the python source code looks like this (with added line breaks for readability) From the code we can see that the encryption is a combination of two cyclic lookup tables of length 40. To decrypt we need to perform the operations in the reverse order.

```python
import sys

chars = ""

from fileinput import input
for line in input():
  chars += line

lookup1 = "\n \"#()*+/1:=[]abcdefghijklmnopqrstuvwxyz"
lookup2 = "ABCDEFGHIJKLMNOPQRSTabcdefghijklmnopqrst"

out = ""

prev = 0
for char in chars:
  cur = lookup1.index(char)
  out += lookup2[(cur - prev) % 40]
  prev = cur

sys.stdout.write(out)
```

### exploitation: First stage decoding

We create a first decoding script that looks like this Running the script give us the following output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.py

```python
#!/usr/bin/python

import sys

ciphertext = 'DLSeGAGDgBNJDQJDCFSFnRBIDjgHoDFCFtHDgJpiHtGDmMAQFnRBJKkBAsTMrsPSDDnEFCFtIbEDtDCIbFCFtHTJDKerFldbFObFCFtLBFkBAAAPFnRBJGEkerFlcPgKkImHnIlATJDKbTbFOkdNnsgbnJRMFnRBNAFkBAAAbrcbTKAkOgFpOgFpOpkBAAAAAAAiClFGIPFnRBaKliCgClFGtIBAAAAAAAOgGEkImHnIl'

lookup1 = "\n \"#()*+/1:=[]abcdefghijklmnopqrstuvwxyz"
lookup2 = "ABCDEFGHIJKLMNOPQRSTabcdefghijklmnopqrst"

out = ""

prev = 0
for char in ciphertext:
  index_2 = lookup2.index(char)
  index_1 = (index_2 + prev) % 40
  out += lookup1[index_1]
  prev = index_1

sys.stdout.write(out)
```

**Expected:** output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.

### exploitation: First stage decoding (command 2)

We create a first decoding script that looks like this Running the script give us the following output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.py

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/C3]
└─$ python decode.py
#asciiorder
#fortychars
#selfinput
#pythontwo

chars = ""
from fileinput import input
for line in input():
    chars += line
b = 1 / 1

for i in range(len(chars)):
    if i == b * b * b:
        print chars[i] #prints
        b += 1 / 1
```

**Expected:** output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.

### exploitation: First stage decoding (command 3)

We create a first decoding script that looks like this Running the script give us the following output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.py

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/C3]
└─$ python decode.py > stage2.py
```

**Expected:** output Note that: The script uses itself as input from the comment on line 3 Python version 2 is expected from the comment on line 4 We save this output as stage2.

### flag_recovery: Get the flag

Finally we run the stage2.py script and give itself as input, remove newlines with tr -d and pass the output to printf to create the flag for us For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/C3]
└─$ printf "<REDACTED_FLAG>" $(python2 ./stage2.py }
```

**Expected:** output to printf to create the flag for us For additional information, please see the references below.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Cryptography/C3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Cryptography/C3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
