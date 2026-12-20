# basic-mod1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9232FB7588CC388D`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/basic-mod1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/basic-mod1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/253

## Concept

Challenge link: https://learn.cylabacademy.org/library/253

## Objective

Reproduce the documented solution for basic-mod1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/253

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
We found this weird message being passed around on the servers, we think we have a working decryption scheme.
Download the message here.
 
Take each number mod 37 and map it to the following character set: 0-25 is the alphabet (uppercase), 
26-35 are the decimal digits, and 36 is an underscore.
 
Wrap your decrypted message in the picoCTF flag format (i.e. <REDACTED_FLAG>)

Hints:
1. Do you know what mod 37 means?
2. mod 37 means modulo 37. It gives the remainder of a number after being divided by 37.

### exploitation: Solution

Let's use the instructions above to create a small Python script called get_flag.py to solve this challenge Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python

# Read the encoded flag as string
with open("message.txt", 'r') as fh:
    enc_string = fh.read().strip()

# Convert to array of numbers
enc_numbers = map(int, enc_string.split())

# Create decode array
base_37 = []
for i in range(26):
    base_37 += chr(ord('A') + i)
for i in range(10):
    base_37 += chr(ord('0') + i)
base_37 += '_'

# Decode flag and print it
flag = []
for x in enc_numbers:
    flag += base_37[x % 37]
print('<REDACTED_FLAG>' % "".join(flag))
```

### exploitation: Solution (command 2)

Let's use the instructions above to create a small Python script called get_flag.py to solve this challenge Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Basic_Mod1]
└─$ chmod +x get_flag.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Basic_Mod1]
└─$ ./get_flag.py
<REDACTED_FLAG>
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/254

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
A new modular challenge! Download the message here.

Take each number mod 41 and find the modular inverse for the result. 

Then map to the following character set: 1-26 are the alphabet, 27-36 are the decimal digits, 
and 37 is an underscore.

Wrap your decrypted message in the picoCTF flag format (i.e. <REDACTED_FLAG>)

Hints:
1. Do you know what the modular inverse is?
2. The inverse modulo z of x is the number, y that when multiplied by x is 1 modulo z
3. It's recommended to use a tool to find the modular inverses

### exploitation: Solution

The code for this challenge is almost identical to the previous challenge. For my implementation of modular inverse I found code on StackOverflow. It's very easy now in Python 3.8 and later... Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python

# Read the encoded flag as string
with open("message.txt", 'r') as fh:
    enc_string = fh.read().strip()

# Convert to array of numbers
enc_numbers = map(int, enc_string.split())

# Create decode array
base_37 = []
for i in range(26):
    base_37 += chr(ord('A') + i)
for i in range(10):
    base_37 += chr(ord('0') + i)
base_37 += '_'

# Decode flag and print it
flag = []
for x in enc_numbers:
    flag += base_37[pow(x, -1, 41) - 1]
print('<REDACTED_FLAG>' % "".join(flag))
```

### exploitation: Solution (command 2)

The code for this challenge is almost identical to the previous challenge. For my implementation of modular inverse I found code on StackOverflow. It's very easy now in Python 3.8 and later... Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Basic_Mod2]
└─$ chmod +x get_flag.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Basic_Mod2]
└─$ ./get_flag.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/basic-mod1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/basic-mod1.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/basic-mod2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
