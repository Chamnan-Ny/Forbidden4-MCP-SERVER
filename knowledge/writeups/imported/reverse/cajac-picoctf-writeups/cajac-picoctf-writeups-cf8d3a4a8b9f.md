# Undo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C77D0367C167C91A`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/General_Skills/Undo.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Undo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/766

## Concept

Challenge link: https://learn.cylabacademy.org/library/766

## Objective

Reproduce the documented solution for Undo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Get the flag

## Tools

netcat

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/766

**Expected:** Level: Easy
Tags: General Skills, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Yahaya Meddy

Description:
Can you reverse a series of Linux text transformations to recover the original flag?
Start searching for the flag here nc xebec.cylabacademy.net 26636

Hints:
1. For text translation and character replacement, see tr command documentation.

### exploitation: Solution

We start by connecting with netcat: We are tasked to find the reverse operations a number of times. Just the part with the reverse command and its parameters and not the full command as shown below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ nc xebec.cylabacademy.net 26636
===Welcome to the Text Transformations Challenge!===

Your goal: step by step, recover the original flag.
At each step, you'll see the transformed flag and a hint.
Enter the correct Linux command to reverse the last transformation.

--- Step 1 ---
Current flag: KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu
Hint: Base64 encoded the string.
Enter the Linux command to reverse it:
```

**Expected:** shown below.

### exploitation: Solution (command 2)

We start by connecting with netcat: We are tasked to find the reverse operations a number of times. Just the part with the reverse command and its parameters and not the full command as shown below.

```bash
--- Step 1 ---
Current flag: KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu
Hint: Base64 encoded the string.
Enter the Linux command to reverse it: echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d
Incorrect. Try again.
Output: [Error] Command not allowed.
Hint: Try reversing: base64

Enter the Linux command to reverse it: base64 -d
Correct!
```

**Expected:** shown below.

### flag_recovery: Get the flag

The commands we should use are rev and tr until we get the flag. The above is the guided mode version of what we also can do manually like this: For additional information, please see the references below.

```bash
--- Step 2 ---
Current flag: )pp08q77p-fa01g@ze0sfa4eG-gk3g-ta1ferirE(lzrqnpn
Hint: Reversed the text.
Enter the Linux command to reverse it: rev
Correct!

--- Step 3 ---
Current flag: npnqrzl(Eriref1at-g3kg-Ge4afs0ez@g10af-p77q80pp)
Hint: Replaced underscores with dashes.
Enter the Linux command to reverse it: tr - _
Correct!

--- Step 4 ---
Current flag: npnqrzl(Eriref1at_g3kg_Ge4afs0ez@g10af_p77q80pp)
Hint: Replaced curly braces with parentheses.
Enter the Linux command to reverse it: tr '()' '{}'
Correct!

--- Step 5 ---
Current flag: <REDACTED_FLAG>
Hint: Applied ROT13 to letters.
Enter the Linux command to reverse it: tr 'A-Za-z' 'N-ZA-Mn-za-m'
Correct!

Congratulations! You've recovered the original flag:
>>> academy{}
```

### flag_recovery: Get the flag (command 2)

The commands we should use are rev and tr until we get the flag. The above is the guided mode version of what we also can do manually like this: For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d
)pp08q77p-fa01g@ze0sfa4eG-gk3g-ta1ferirE(lzrqnpn

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d | rev
npnqrzl(Eriref1at-g3kg-Ge4afs0ez@g10af-p77q80pp)

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d | rev | tr - _
npnqrzl(Eriref1at_g3kg_Ge4afs0ez@g10af_p77q80pp)

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d | rev | tr - _ | tr '()' '{}'
<REDACTED_FLAG>

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/General_Skills/Undo]
└─$ echo 'KXBwMDhxNzdwLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShsenJxbnBu' | base64 -d | rev | tr - _ | tr '()' '{}' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
academy{}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/General_Skills/Undo.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/General_Skills/Undo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
