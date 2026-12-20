# Safe Opener 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6136686FE93A1584`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Safe_Opener_2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Safe_Opener_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/375 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

## Concept

Challenge link: https://learn.cylabacademy.org/library/375 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

## Objective

Reproduce the documented solution for Safe Opener 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Grepping for the flag solution
- Decompiling with JD-GUI solution

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/375 There are several ways to solve this challenge. Here are two solutions presented in increasing difficulty.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL
 
Description:
What can you do with this file?

I forgot the key to my safe but this file is supposed to help me with retrieving the lost key.  
Can you help me unlock my safe?
 
Hints:
1. Download and try to decompile the file.

### flag_recovery: Grepping for the flag solution

On easy challenges it's always recommended to search for the flag in plain text with strings and grep.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Safe_Opener_2]
└─$ strings -a -n 8 SafeOpener.class | grep picoCTF
,<REDACTED_FLAG>
```

### exploitation: Decompiling with JD-GUI solution

A more sofisticated solution is to decompile the file in JD-GUI and study the code. You find the flag in the openSafe function (but it's redacted here). For additional information, please see the references below.

```c
public static boolean openSafe(String password)
  {
    String encodedkey = "<REDACTED_FLAG>";
    if (password.equals(encodedkey))
    {
      System.out.println("Sesame open");
      return true;
    }
    System.out.println("Password is incorrect\n");
    return false;
  }
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Safe_Opener_2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Safe_Opener_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
