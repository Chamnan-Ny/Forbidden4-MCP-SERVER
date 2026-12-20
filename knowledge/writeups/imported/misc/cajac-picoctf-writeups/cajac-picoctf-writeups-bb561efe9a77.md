# 2Warm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23857F62BA013CB2`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/2Warm.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/2Warm.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/86

## Concept

Challenge link: https://learn.cylabacademy.org/library/86

## Objective

Reproduce the documented solution for Warmed Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Convert in Python
- Convert with bc
- Convert directly in bash

## Tools

python, strings

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/86

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY TUNITIS
 
Description:
Can you convert the number 42 (base 10) to binary (base 2)?

Hints:
1. Submit your answer in our competition's flag format. For example, if your answer was '11111', 
   you would submit '<REDACTED_FLAG>' as the flag.

### analysis: Convert in Python

We can use an interactive Python session to do the work for us with the bin function.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/2Warm]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print('<REDACTED_FLAG>')
<REDACTED_FLAG>
>>> exit()
```

### analysis: Convert with bc

Alternatively, we can use the tool bc to do the convertion. Install it with sudo apt install bc if it isn't installed already. In this case you need to construct the complete flag manually. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/2Warm]
└─$ echo "obase=2; 42" | bc
101010
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/58

**Expected:** Level: Easy
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C/DANNY TUNITIS

Description:
What is 0x3D (base 16) in decimal (base 10)?

Hints:
1. Submit your answer in our flag format. For example, if your answer was '22', 
   you would submit '<REDACTED_FLAG>' as the flag.

### analysis: Convert in Python

We can use an interactive Python session to do the work for us with the str function and the fact that Python understands hexadecimal numbers.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Warmed_Up]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> print('<REDACTED_FLAG>')
<REDACTED_FLAG>
>>> exit()
```

### analysis: Convert with bc

Alternatively, we can use the tool bc to do the convertion. Install it with sudo apt install bc if it isn't installed already. In this case you need to construct the complete flag manually.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Warmed_Up]
└─$ echo "ibase=16; 3D" | bc
61
```

### analysis: Convert directly in bash

Finally, we can convert directly in bash As before, you need to construct the complete flag manually in this case. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Warmed_Up]
└─$ echo $((16#3d))
61
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/2Warm.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/2Warm.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Warmed_Up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
