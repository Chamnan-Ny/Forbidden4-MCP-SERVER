# Big Zip

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84FB32E06014B86E`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/General_Skills/Big_Zip.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/General_Skills/Big_Zip.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/322

## Concept

Challenge link: https://learn.cylabacademy.org/library/322

## Objective

Reproduce the documented solution for Big Zip and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/322

**Expected:** Level: Easy
Points: 100
Tags: Challenge Library Exclusive, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Unzip this archive and find the flag.

Hints:
1. Can grep be instructed to look at every file in a directory and its subdirectories?

### exploitation: Solution

We start by unzipping the file The file listing is looong so we definetly needs to search for the flag with grep. Search recusively (-r), with extended regular expressions (-E), output only the matching text (-o), and suppress output of file names (-h). For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/General_Skills/Big_Zip]
└─$ unzip big-zip-files.zip
Archive:  big-zip-files.zip
   creating: big-zip-files/
 extracting: big-zip-files/jpvaawkrpno.txt
  inflating: big-zip-files/oxbcyjsy.txt
  inflating: big-zip-files/hllhxlvvdgiii.txt
  inflating: big-zip-files/bdvnqbuutefealgveyiqd.txt
  inflating: big-zip-files/fudfsewmaafsbniiyktzr.txt
   creating: big-zip-files/folder_fqmjtuthge/
  inflating: big-zip-files/folder_fqmjtuthge/file_eaigogtrdslbxenbnfisxepj.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_ygocxgpzuxqjwfs.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_lqqprxhjtarithwygepdnlf.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_pdpygeaphbafepdzw.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_wwxeisxucykwqtkgcrkv.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_aowfebnypzsretakipi.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_jlfivzrgcubr.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_pnwvfhejwcqseezvmdv.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_lajnafrfzk.txt
  inflating: big-zip-files/folder_fqmjtuthge/file_zqjgjdxgn.txt
   creating: big-zip-files/folder_fqmjtuthge/folder_woanzvubrt/
```

**Expected:** output only the matching text (-o), and suppress output of file names (-h).

### exploitation: Solution (command 2)

We start by unzipping the file The file listing is looong so we definetly needs to search for the flag with grep. Search recusively (-r), with extended regular expressions (-E), output only the matching text (-o), and suppress output of file names (-h). For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/General_Skills/Big_Zip]
└─$ grep -r -E -o -h '<REDACTED_FLAG>' big-zip-files
<REDACTED_FLAG>
```

**Expected:** output only the matching text (-o), and suppress output of file names (-h).

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/General_Skills/Big_Zip.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/General_Skills/Big_Zip.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
