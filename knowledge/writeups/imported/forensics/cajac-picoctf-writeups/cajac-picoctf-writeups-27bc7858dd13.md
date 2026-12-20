# Riddle Registry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35199D3139AB62AD`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_CMU-Africa/Forensics/Riddle_Registry.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Riddle_Registry.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/530

## Concept

We start with some basic file analysis of the document. The Author field look strange, like Base64-encoded) data.

## Objective

Reproduce the documented solution for Riddle Registry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Get the flag

## Tools

file, exiftool

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/530

**Expected:** Level: Easy
Points: 50
Tags: Forensics, picoMini by CMU-Africa, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Prince Niyonshuti N.

Description:
Hi, intrepid investigator! 📄🔍 You've stumbled upon a peculiar PDF filled with what seems like nothing more than 
garbled nonsense. But beware! Not everything is as it appears. Amidst the chaos lies a hidden treasure—an elusive 
flag waiting to be uncovered.

Find the PDF file here Hidden Confidential Document and uncover the flag within the metadata.

Hints:
1. Don't be fooled by the visible text; it’s just a decoy!
2. Look beyond the surface for hidden clues

### analysis: Basic file analysis

We start with some basic file analysis of the document. The Author field look strange, like Base64-encoded) data.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Riddle_Registry]
└─$ file confidential.pdf
confidential.pdf: PDF document, version 1.7, 1 page(s)

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Riddle_Registry]
└─$ exiftool confidential.pdf
ExifTool Version Number         : 13.50
File Name                       : confidential.pdf
Directory                       : .
File Size                       : 183 kB
File Modification Date/Time     : 2026:07:16 07:03:19+02:00
File Access Date/Time           : 2026:07:16 07:03:19+02:00
File Inode Change Date/Time     : 2026:07:16 07:03:19+02:00
File Permissions                : -rwxrwxrwx
File Type                       : PDF
File Type Extension             : pdf
MIME Type                       : application/pdf
PDF Version                     : 1.7
Linearized                      : No
Page Count                      : 1
Producer                        : PyPDF2
Author                          : cGljb0NURntwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV9mOTQzMDBjNH0=
```

### flag_recovery: Get the flag

Let's extract and decode it. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Riddle_Registry]
└─$ exiftool -T -Author confidential.pdf
cGljb0NURntwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV9mOTQzMDBjNH0=

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Forensics/Riddle_Registry]
└─$ exiftool -T -Author confidential.pdf | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_CMU-Africa/Forensics/Riddle_Registry.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Forensics/Riddle_Registry.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
