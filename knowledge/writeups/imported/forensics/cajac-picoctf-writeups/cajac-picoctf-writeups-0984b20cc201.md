# Mob psycho

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-669D8D29C6E2EEE0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Forensics/Mob_psycho.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/Mob_psycho.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/420

## Concept

We start by unpacking the apk-file) with unzip Let's be optimistic and grep for the flag This looks like hex-encoding.

## Objective

Reproduce the documented solution for Mob psycho and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Unpacking and basic analysis
- Get the flag

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/420

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2024, Forensics, browser_webshell_solvable, apk
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: NGIRIMANA SCHADRACK

Description:
Can you handle APKs?

Download the android apk here.

Hints:
1. Did you know you can unzip APK files?
2. Now you have the whole host of shell tools for searching these files.

### analysis: Unpacking and basic analysis

We start by unpacking the apk-file) with unzip Let's be optimistic and grep for the flag This looks like hex-encoding.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Mob_psycho]
└─$ unzip mobpsycho.apk
Archive:  mobpsycho.apk
   creating: res/
   creating: res/anim/
  inflating: res/anim/abc_fade_in.xml
  inflating: res/anim/abc_fade_out.xml
  inflating: res/anim/abc_grow_fade_in_from_bottom.xml
  inflating: res/anim/abc_popup_enter.xml
  inflating: res/anim/abc_popup_exit.xml
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Mob_psycho]
└─$ grep -iR picoCTF *  

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Mob_psycho]
└─$ strings mobpsycho.apk | grep flag   
res/color/flag.txtUT
res/color/flag.txtUT

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Mob_psycho]
└─$ cat res/color/flag.txt                                     
7069636f4354467b6178386d433052553676655f4e5838356c346178386d436c5f61336562356163327d

### flag_recovery: Get the flag

Decode with xxd like this For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Forensics/Mob_psycho]
└─$ cat res/color/flag.txt | xxd -r -p
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Forensics/Mob_psycho.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Forensics/Mob_psycho.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
