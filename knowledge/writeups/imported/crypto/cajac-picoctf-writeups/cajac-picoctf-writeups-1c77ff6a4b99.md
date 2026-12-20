# interencdec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C135ECE7ADDAAA5`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Cryptography/interencdec.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Cryptography/interencdec.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/418

## Concept

Challenge link: https://learn.cylabacademy.org/library/418

## Objective

Reproduce the documented solution for interencdec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Base64-decoding
- Base64-decoding (command 2)
- Base64-decoding (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/418

**Expected:** Level: Easy
Points: 50
Tags: picoCTF 2024, Cryptography, base64, browser_webshell_solvable, caesar
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: NGIRIMANA SCHADRACK
 
Description:
Can you get the real meaning from this file.

Download the file here.

Hints:
1. Engaging in various decoding processes is of utmost importance

### exploitation: Base64-decoding

The given enc_file file contains the following: The padding characters (=) at the end reveals that this is likely base64-encoded data. Let's decode it with base64: Still base64-endoded but in python byte-format. Another round of decoding: Now this looks like a rotation cipher like Caesar or ROT13. The caesar cipher rotates 3 positions whereas ROT13 rotates 13 positions.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/interencdec]
└─$ cat enc_flag
YidkM0JxZGtwQlRYdHFhR3g2YUhsZmF6TnFlVGwzWVROclh6ZzJhMnd6TW1zeWZRPT0nCg==
```

**Expected:** reveals that this is likely base64-encoded data.

### exploitation: Base64-decoding (command 2)

The given enc_file file contains the following: The padding characters (=) at the end reveals that this is likely base64-encoded data. Let's decode it with base64: Still base64-endoded but in python byte-format. Another round of decoding: Now this looks like a rotation cipher like Caesar or ROT13. The caesar cipher rotates 3 positions whereas ROT13 rotates 13 positions.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/interencdec]
└─$ cat enc_flag | base64 -d
b'd3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ=='
```

**Expected:** reveals that this is likely base64-encoded data.

### exploitation: Base64-decoding (command 3)

The given enc_file file contains the following: The padding characters (=) at the end reveals that this is likely base64-encoded data. Let's decode it with base64: Still base64-endoded but in python byte-format. Another round of decoding: Now this looks like a rotation cipher like Caesar or ROT13. The caesar cipher rotates 3 positions whereas ROT13 rotates 13 positions.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/interencdec]
└─$ echo "d3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ==" | base64 -d
<REDACTED_FLAG>
```

**Expected:** reveals that this is likely base64-encoded data.

### flag_recovery: Get the flag - caesar tool solution

We can try to bruteforce the cipher with the caesar tool from the bsdgames package. The tool uses English letter frequency statistics to crack the cipher. Install it with sudo apt install bsdgames if needed. Success, we get the flag.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/interencdec]
└─$ echo "d3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ==" | base64 -d | caesar
<REDACTED_FLAG>
```

### flag_recovery: Get the flag - python script solution

A more manual approach is to brute-force the cipher with a python script This also gives us the flag and tells us that the rotation used was 19 characters. For additional information, please see the references below.

```python
#!/usr/bin/python

import string

alphabet = string.ascii_lowercase
alpha_len = len(alphabet)

def shift(cipher_text, key):
    result = ''
    for c in cipher_text:
        if c.islower():
            result += alphabet[(alphabet.index(c) + key) % alpha_len]
        elif c.isupper():
            result += alphabet[(alphabet.index(c.lower()) + key) % alpha_len].upper()
        else:
            result += c
    return result

# Encrypted data after base64-decoding (twice)
enc_data = '<REDACTED_FLAG>'

for i in range(1, alpha_len+1):
    plain = shift(enc_data, i)
    if ('picoCTF' in plain):
        print("ROT-%02d: %s" % (i, plain))
```

**Expected:** gives us the flag and tells us that the rotation used was 19 characters.

### flag_recovery: Get the flag - python script solution (command 2)

A more manual approach is to brute-force the cipher with a python script This also gives us the flag and tells us that the rotation used was 19 characters. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Cryptography/interencdec]
└─$ ./solve.py
ROT-19: <REDACTED_FLAG>
```

**Expected:** gives us the flag and tells us that the rotation used was 19 characters.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Cryptography/interencdec.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Cryptography/interencdec.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
