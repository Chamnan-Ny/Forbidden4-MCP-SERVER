# Python Wrangling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8127F3D177AB3C1`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/General_Skills/Python_Wrangling.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Python_Wrangling.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/166

## Concept

Challenge link: https://learn.cylabacademy.org/library/166

## Objective

Reproduce the documented solution for Python Wrangling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

wget, python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/166

**Expected:** Level: Medium
Points: 10
Tags: picoCTF 2021, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
Python scripts are invoked kind of like programs in the Terminal... 
Can you run this Python script using this password to get the flag?
 
Hints:
1. Get the Python script accessible in your shell by entering the following command in the Terminal prompt: 
   $ wget https://mercury.picoctf.net/static/1b247b1631eb377d9392bfa4871b2eb1/ende.py
2. $ man python

### exploitation: Solution

Given in the challenge are: A python script to run A file with a password A file with an encrypted flag Check out the Python script if you like but there is no need for that to solve the challenge. This challenge is just an exercise in running Python scripts. Run the Python script like this Ah, we need to supply the script with parameters. The -e probably stands for encrypt and -d for decrypt and we want to decrypt. So get the password And then decrypt the flag And there we have the flag. For ad

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Python_Wrangling]
└─$ python ende.py
Usage: ende.py (-e/-d) [file]
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Python_Wrangling]
└─$ cat pw.txt 
dbd1bea4dbd1bea4dbd1bea4dbd1bea4

### exploitation: Solution (command 2)

Given in the challenge are: A python script to run A file with a password A file with an encrypted flag Check out the Python script if you like but there is no need for that to solve the challenge. This challenge is just an exercise in running Python scripts. Run the Python script like this Ah, we need to supply the script with parameters. The -e probably stands for encrypt and -d for decrypt and we want to decrypt. So get the password And then decrypt the flag And there we have the flag. For ad

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Python_Wrangling]
└─$ python ende.py -d flag.txt.en
Please enter the password:<REDACTED_SECRET>
<REDACTED_FLAG>
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Python_Wrangling]
└─$ cat pw.txt 
dbd1bea4dbd1bea4dbd1bea4dbd1bea4

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/General_Skills/Python_Wrangling.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Python_Wrangling.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
