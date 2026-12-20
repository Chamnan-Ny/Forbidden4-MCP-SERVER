# Transformation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3583FE748D19D14`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/Transformation.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/Transformation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/104

## Concept

Challenge link: https://learn.cylabacademy.org/library/104

## Objective

Reproduce the documented solution for Transformation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyze the given information
- Python reverse decoder
- Python reverse decoder (command 2)

## Tools

python, file, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/104

**Expected:** Level: Easy
Points: 20
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MADSTACKS

Description:
I wonder what this really is... enc 

''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])

Hints:
1. You may find some decoders online

### analysis: Analyze the given information

Let's start by looking at what we have. We have an encoded file that looks like Chinese when viewed with UTF-8 encoding. We also have the Python code snippet that encoded the data. It uses list comprehension, the << (left bitwise shift) operator and the ord and chr functions to encode the flag as a 16-bit string. ''.join([chr((ord(flag[i]) << 8) + ord(flag[i + 1])) for i in range(0, len(flag), 2)])

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/Transformation]
└─$ cat enc
灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸弲㘶㠴挲ぽ
```

### exploitation: Python reverse decoder

Alternatively, we can put together a Python script that reverses what was done. Something like this Then, make sure the script is executable and run it to get the flag And we have that flag again.

```python
#!/usr/bin/python
# -*- coding: utf-8 -*-

enc_flag = '灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸弲㘶㠴挲ぽ'    

flag = ''
for i in range(0, len(enc_flag)):
    flag += chr(ord(enc_flag[i]) >> 8)
    flag += chr(ord(enc_flag[i]) - ((ord(enc_flag[i])>>8)<<8))
print(flag)
```

### exploitation: Python reverse decoder (command 2)

Alternatively, we can put together a Python script that reverses what was done. Something like this Then, make sure the script is executable and run it to get the flag And we have that flag again.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/Transformation]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/Transformation]
└─$ ./solve.py
<REDACTED_FLAG>
```

### exploitation: Python encoding brute forcer

Finally, we can assume that a standard encoding scheme was used and just brute force all combinations Then we run the script and hope for the best And there we have the flag in yet another way.

```python
#!/usr/bin/python

import string

# From https://stackoverflow.com/questions/1728376/get-a-list-of-all-the-encodings-python-can-encode-to, Python 3.8 list
encodings = ['ascii', 'big5', 'big5hkscs', 'cp037', 'cp273', 'cp424', 'cp437', 'cp500', 'cp720', 'cp737', 'cp775', 'cp850',
    'cp852', 'cp855', 'cp856', 'cp857', 'cp858', 'cp860', 'cp861', 'cp862', 'cp863', 'cp864', 'cp865', 'cp866', 'cp869',
    'cp874', 'cp875', 'cp932', 'cp949', 'cp950', 'cp1006', 'cp1026', 'cp1125', 'cp1140', 'cp1250', 'cp1251', 'cp1252',
    'cp1253', 'cp1254', 'cp1255', 'cp1256', 'cp1257', 'cp1258', 'euc_jp', 'euc_jis_2004', 'euc_jisx0213', 'euc_kr', 'gb2312',
    'gbk', 'gb18030', 'hz', 'iso2022_jp', 'iso2022_jp_1', 'iso2022_jp_2', 'iso2022_jp_2004', 'iso2022_jp_3', 'iso2022_jp_ext',
    'iso2022_kr', 'latin_1', 'iso8859_2', 'iso8859_3', 'iso8859_4', 'iso8859_5', 'iso8859_6', 'iso8859_7', 'iso8859_8',
    'iso8859_9', 'iso8859_10', 'iso8859_11', 'iso8859_13', 'iso8859_14', 'iso8859_15', 'iso8859_16', 'johab', 'koi8_r',
    'koi8_t', 'koi8_u', 'kz1048', 'mac_cyrillic', 'mac_greek', 'mac_iceland', 'mac_latin2', 'mac_roman', 'mac_turkish',
    'ptcp154', 'shift_jis', 'shift_jis_2004', 'shift_jisx0213', 'utf_32', 'utf_32_be', 'utf_32_le', 'utf_16', 'utf_16_be',
    'utf_16_le', 'utf_7', 'utf_8', 'utf_8_sig']

flag_format = 'picoCTF'

# Read the encoded flag
with open("enc", 'r') as fh:
    enc_flag = fh.read().strip()

for enc in encodings:
    try:
        plain = enc_flag.encode(enc).decode()
        if (flag_format in plain):
            print(f"Flag found with encoding {enc}: {plain}")
    except:
        pass
```

### exploitation: Python encoding brute forcer (command 2)

Finally, we can assume that a standard encoding scheme was used and just brute force all combinations Then we run the script and hope for the best And there we have the flag in yet another way.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/Transformation]
└─$ ./bf_encoding.py
Flag found with encoding utf_16_be: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/Transformation.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/Transformation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
