# runme.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09BE047CBB5CA13F`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/runme.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/runme.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/250

## Concept

Challenge link: https://learn.cylabacademy.org/library/250

## Objective

Reproduce the documented solution for runme.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

wget, python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/250

**Expected:** Level: Easy
Points: 5
Tags: Beginner picoMini 2022, General Skills, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SUJEET KUMAR
 
Description:
Run the runme.py script to get the flag. 
Download the script with your browser or with wget in the webshell.
Download runme.py Python script

Hints:
1. If you have Python on your computer, you can download the script normally and run it. 
   Otherwise, use the wget command in the webshell.
2. To use wget in the webshell, first right click on the download link and select 'Copy Link' or 'Copy Link Address'
3. Type everything after the dollar sign in the webshell: 
   $ wget , then paste the link after the space after wget and press enter. 
   This will download the script for you in the webshell so you can run it!
4. Finally, to run the script, type everything after the dollar sign and then press enter: 
   $ python3 runme.py You should have the flag now!

### exploitation: Solution

This challenge is very straight forward, but let's start with looking at the script And there is our flag (but it's redacted above). If we still want to run the script we can certainly do that. Either explicitly with Python Or by making sure it is executable and then run it stand-alone

```python
#!/usr/bin/python3
################################################################################
# Python script which just prints the flag
################################################################################

flag ='<REDACTED_FLAG>'
print(flag)
```

### exploitation: Solution (command 2)

This challenge is very straight forward, but let's start with looking at the script And there is our flag (but it's redacted above). If we still want to run the script we can certainly do that. Either explicitly with Python Or by making sure it is executable and then run it stand-alone

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Runme.py]
└─$ python runme.py
<REDACTED_FLAG>
```

### exploitation: Solution (command 3)

This challenge is very straight forward, but let's start with looking at the script And there is our flag (but it's redacted above). If we still want to run the script we can certainly do that. Either explicitly with Python Or by making sure it is executable and then run it stand-alone

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Runme.py]
└─$ chmod +x runme.py

┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/Runme.py]
└─$ ./runme.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/runme.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/runme.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
