# file-run1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F107096878C914BA`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/file-run1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/file-run1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/266

## Concept

Challenge link: https://learn.cylabacademy.org/library/266

## Objective

Reproduce the documented solution for file-run1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/266

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
A program has been provided to you, what happens if you try to run it on the command line?

Download the program here.

Hints:
1. To run the program at all, you must make it executable (i.e. $ chmod +x run)
2. Try running it by adding a '.' in front of the path to the file (i.e. $ ./run)

### exploitation: Solution

This challenge is really simple and the hints give it all away If you need more information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run1]
└─$ chmod +x run

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run1]
└─$ ./run
The flag is: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/file-run1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/file-run1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
