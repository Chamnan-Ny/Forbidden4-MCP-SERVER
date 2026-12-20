# convertme.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90A254701B234FCF`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/convertme.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/convertme.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/239

## Concept

Challenge link: https://learn.cylabacademy.org/library/239

## Objective

Reproduce the documented solution for convertme.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Convert using Python
- Convert using bc

## Tools

wget, python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/239

**Expected:** Level: Easy
Points: 15
Tags: Beginner picoMini 2022, General Skills, base, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Run the Python script and convert the given number from decimal to binary to get the flag.

Download Python script

Hints:
1. Look up a decimal to binary number conversion app on the web or use your computer's calculator!
2. The str_xor function does not need to be reverse engineered for this challenge.
3. If you have Python on your computer, you can download the script normally and run it. 
   Otherwise, use the wget command in the webshell.
4. To use wget in the webshell, first right click on the download link and select 'Copy Link' or 'Copy Link Address'
5. Type everything after the dollar sign in the webshell: $ wget , then paste the link after the space after wget and press enter. 
   This will download the script for you in the webshell so you can run it!
6. Finally, to run the script, type everything aft

### exploitation: Solution

Start by running the script and see what random number is selected You can solve the conversion in a number of ways aside from calculating the result manually: Use an online service such as RapidTables to do the calculation Use an interactive Python session in another window Use the linux bc command in another window

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Convertme.py]
└─$ python convertme.py
If 25 is in decimal base, what is it in binary base?
Answer:
```

### analysis: Convert using Python

Converting the number to binary with the bin function Skip the initial '0b' when you enter your answer

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Convertme.py]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> bin(25)
'0b11001'
>>> quit()
```

### analysis: Convert using bc

Alternatively, you can use the linux bc command. Install it with sudo apt install bc if it isn't installed already.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Convertme.py]
└─$ echo "obase=2; 25" | bc
11001
```

### flag_recovery: Get the flag

Then we fill in the answer and get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Convertme.py]
└─$ python convertme.py
If 25 is in decimal base, what is it in binary base?
Answer: 11001
That is correct! Here's your flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/convertme.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/convertme.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
