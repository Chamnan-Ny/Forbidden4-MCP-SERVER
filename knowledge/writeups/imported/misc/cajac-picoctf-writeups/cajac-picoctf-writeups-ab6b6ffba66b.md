# First Find

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A44AF4ED6A6DBE5C`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/General_Skills/First_Find.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/General_Skills/First_Find.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/320

## Concept

Challenge link: https://learn.cylabacademy.org/library/320

## Objective

Reproduce the documented solution for First Find and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/320

**Expected:** Level: Easy
Points: 100
Tags: Challenge Library Exclusive, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Unzip this archive and find the file named 'uber-secret.txt'

Hints:
(None)

### exploitation: Solution

We start by unzipping the file The path to the file is visible in the middle of the file listing (prefixed with extracting) but let's search for it anyway Finally, display the flag with cat For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/General_Skills/Fist_Find]
└─$ unzip files.zip
Archive:  files.zip
   creating: files/
   creating: files/satisfactory_books/
   creating: files/satisfactory_books/more_books/
  inflating: files/satisfactory_books/more_books/37121.txt.utf-8
  inflating: files/satisfactory_books/23765.txt.utf-8
  inflating: files/satisfactory_books/16021.txt.utf-8
  inflating: files/13771.txt.utf-8
   creating: files/adequate_books/
   creating: files/adequate_books/more_books/
   creating: files/adequate_books/more_books/.secret/
   creating: files/adequate_books/more_books/.secret/deeper_secrets/
   creating: files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/
 extracting: files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/uber-secret.txt
  inflating: files/adequate_books/more_books/1023.txt.utf-8
  inflating: files/adequate_books/46804-0.txt
  inflating: files/adequate_books/44578.txt.utf-8
   creating: files/acceptable_books/
   creating: files/acceptable_books/more_books/
  inflating: files/acceptable_books/more_books/40723.txt.utf-8
  inflating: files/acceptable_books/17880.txt.utf-8
  inflating: files/acceptable_books/17879.txt.utf-8
  inflating: files/14789.txt.utf-8
```

### exploitation: Solution (command 2)

We start by unzipping the file The path to the file is visible in the middle of the file listing (prefixed with extracting) but let's search for it anyway Finally, display the flag with cat For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/General_Skills/Fist_Find]
└─$ find files -name uber-secret.txt
files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/uber-secret.txt
```

### exploitation: Solution (command 3)

We start by unzipping the file The path to the file is visible in the middle of the file listing (prefixed with extracting) but let's search for it anyway Finally, display the flag with cat For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/General_Skills/Fist_Find]
└─$ cat files/adequate_books/more_books/.secret/deeper_secrets/deepest_secrets/uber-secret.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/General_Skills/First_Find.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/General_Skills/First_Find.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
