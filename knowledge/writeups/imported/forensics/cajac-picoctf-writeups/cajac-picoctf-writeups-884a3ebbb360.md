# WhitePages

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE9739D6FD04394F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/WhitePages.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/WhitePages.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/51

## Concept

Challenge link: https://learn.cylabacademy.org/library/51

## Objective

Reproduce the documented solution for WhitePages and recover the flag.

## Prerequisites

- Let's start by checking the file. It is somewhat hard to see but the file consists of two types of Unicode whitespace characters: Normal SPACE (U+0020, hex 20) EM SPACE (U+2003, hex e2 80 83) Converting hex values to Unicode code points can be done with: And converting code point to hex values can be done with:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the setup
- Analyse the setup (command 2)
- Analyse the setup (command 3)

## Tools

python, file, john

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/51

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JOHN HAMMOND
 
Description:
I stopped using YellowPages and moved onto WhitePages... but the page they gave me is all blank!

Hints:
(None)

### analysis: Analyse the setup

Let's start by checking the file. It is somewhat hard to see but the file consists of two types of Unicode whitespace characters: Normal SPACE (U+0020, hex 20) EM SPACE (U+2003, hex e2 80 83) Converting hex values to Unicode code points can be done with: And converting code point to hex values can be done with:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/WhitePages]
└─$ file whitepages.txt
whitepages.txt: Unicode text, UTF-8 text, with very long lines (1376), with no line terminators

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/WhitePages]
└─$ xxd -g 1 -l 128 whitepages.txt
00000000: e2 80 83 e2 80 83 e2 80 83 e2 80 83 20 e2 80 83  ............ ...
00000010: 20 e2 80 83 e2 80 83 e2 80 83 e2 80 83 e2 80 83   ...............
00000020: 20 e2 80 83 e2 80 83 20 e2 80 83 e2 80 83 e2 80   ...... ........
00000030: 83 e2 80 83 20 e2 80 83 e2 80 83 20 e2 80 83 20  .... ...... ...
00000040: 20 20 e2 80 83 e2 80 83 e2 80 83 e2 80 83 e2 80    ..............
00000050: 83 20 20 e2 80 83 20 e2 80 83 e2 80 83 20 e2 80  .  ... ...... ..
00000060: 83 20 20 e2 80 83 e2 80 83 e2 80 83 20 20 e2 80  .  .........  ..
00000070: 83 20 20 e2 80 83 20 20 20 20 e2 80 83 20 e2 80  .  ...    ... ..
```

### analysis: Analyse the setup (command 2)

Let's start by checking the file. It is somewhat hard to see but the file consists of two types of Unicode whitespace characters: Normal SPACE (U+0020, hex 20) EM SPACE (U+2003, hex e2 80 83) Converting hex values to Unicode code points can be done with: And converting code point to hex values can be done with:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/WhitePages]
└─$ echo -ne '\xe2\x80\x83' | iconv -f 'utf-8' -t 'utf-16be' | xxd -p
2003                                        ...
```

### analysis: Analyse the setup (command 3)

Let's start by checking the file. It is somewhat hard to see but the file consists of two types of Unicode whitespace characters: Normal SPACE (U+0020, hex 20) EM SPACE (U+2003, hex e2 80 83) Converting hex values to Unicode code points can be done with: And converting code point to hex values can be done with:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/WhitePages]
└─$ echo -n $'\u2003' | xxd -g 1
00000000: e2 80 83                                         ...
```

### exploitation: Write a Python decoder

Let's write a Python script that assumes these spaces form a binary string of ascii characters.

```python
#!/usr/bin/python

# Convert to binary string
with open("whitepages.txt", mode="r", encoding="utf8") as f:
    result = ""
    text = f.read(1)
    while text:
        if text == u'\u2003':   # EM SPACE
            result += '0'
        elif text == u'\u0020': # SPACE
            result += '1'
        text = f.read(1)

# Divide the binary string into array of 8-bit binary chunks
n = 8
split_result = [result[i:i+n] for i in range(0, len(result), n)]

# Convert to ascii text
flag = ""
for item in split_result:
    flag += chr(int(str(item), 2))
print(flag)
```

### flag_recovery: Get the flag

Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/WhitePages]
└─$ ./decode.py

                picoCTF

                SEE PUBLIC RECORDS & BACKGROUND REPORT
                5000 Forbes Ave, Pittsburgh, PA 15213
                <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/WhitePages.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/WhitePages.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
