# file-run2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-523B69E6CD285B97`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/file-run2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/file-run2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/267

## Concept

Challenge link: https://learn.cylabacademy.org/library/267

## Objective

Reproduce the documented solution for file-run2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/267

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG
 
Description:
Another program, but this time, it seems to want some input. 
What happens if you try to run it on the command line with input "Hello!"?
 
Download the program here.

Hints:
1. Try running it and add the phrase "Hello!" with a space in front (i.e. "./run Hello!")

### exploitation: Solution

Like the previous challenge this challenge is really simple and the hint give it all away. But let's play around with it anyway If you need more information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run2]
└─$ chmod +x run

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run2]
└─$ ./run
Run this file with only one argument

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run2]
└─$ ./run My_argument
Won't you say 'Hello!' to me first?

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/File_Run2]
└─$ ./run Hello!
The flag is: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/file-run2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/file-run2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
