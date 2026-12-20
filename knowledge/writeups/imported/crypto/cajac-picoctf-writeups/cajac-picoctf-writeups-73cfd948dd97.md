# Easy1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D714F059A5244B64`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Cryptography/Easy1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Easy1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/43

## Concept

Challenge link: https://learn.cylabacademy.org/library/43

## Objective

Reproduce the documented solution for Easy1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Write a Python decoder
- Write a Python decoder (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/43

**Expected:** Level: Medium
Tags: picoCTF 2019, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX FULTON/DANNY

Description:
The one time pad can be cryptographically secure, but not when you know the key. 
Can you solve this? 

We've given you the encrypted flag, key, and a table to help UFJKXQZQUNB with the key of SOLVECRYPTO. 
Can you use this table to solve it?.

Hints:
1. Submit your answer in our flag format. For example, if your answer was 'hello', 
   you would submit '<REDACTED_FLAG>' as the flag.
2. Please use all caps for the message.

### exploitation: Write a Python decoder

Alternatively, you can write a Python script to do the decoding Then we make sure the script is executable and run it to get the flag For additional information, please see the references below.

```python
#!/usr/bin/python

def decode(chiffer, key):
    return chr((ord(chiffer) - ord(key))%26 + ord('A'))

chiffer = 'UFJKXQZQUNB'
key = 'SOLVECRYPTO'

result = ''
for pos in range(0, len(chiffer)):
    result += decode(chiffer[pos], key[pos])
print(f"<REDACTED_FLAG>")
```

### exploitation: Write a Python decoder (command 2)

Alternatively, you can write a Python script to do the decoding Then we make sure the script is executable and run it to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Easy1]
└─$ chmod +x decode.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Cryptography/Easy1]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Cryptography/Easy1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Cryptography/Easy1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
