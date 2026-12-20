# Sleuthkit Apprentice picoCTF 2022 Solution - picoctf 2022 sleuthkit apprentice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F560ECF498F07AF`
> Repository: url/picoctfsolutions-com-44d12ed1ee
> Original path: https://picoctfsolutions.com/picoctf-2022-sleuthkit-apprentice
> Source: https://picoctfsolutions.com/picoctf-2022-sleuthkit-apprentice
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A full disk image hides the flag in a text file inside /root/. Use Sleuth Kit command-line tools (mmls, fls, icat) to find the file by inode and extract its contents.

## Concept

A full disk image hides the flag in a text file inside /root/. Use Sleuth Kit command-line tools (mmls, fls, icat) to find the file by inode and extract its contents.

## Objective

Apply the documented picoctf 2022 sleuthkit apprentice technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A full disk image hides the flag in a text file inside /root/. Use Sleuth Kit command-line tools (mmls, fls, icat) to find the file by inode and extract its contents.
- picoctf 2022 sleuthkit apprentice

## Tools

file, sleuthkit

## Phases

### analysis: Recognize picoctf 2022 sleuthkit apprentice

A full disk image hides the flag in a text file inside /root/. Use Sleuth Kit command-line tools (mmls, fls, icat) to find the file by inode and extract its contents.

### exploitation: picoctf 2022 sleuthkit apprentice

Apply the documented picoctf 2022 sleuthkit apprentice technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 disk.flag.img.gz

### analysis: picoctf 2022 sleuthkit apprentice (implementation 2)

Apply the documented picoctf 2022 sleuthkit apprentice technique with challenge-specific parameters and inspect the result.

**Expected:** mmls
 disk.flag.img

### analysis: picoctf 2022 sleuthkit apprentice (implementation 3)

Apply the documented picoctf 2022 sleuthkit apprentice technique with challenge-specific parameters and inspect the result.

**Expected:** fls
 -r
 -o
 
 disk.flag.img
 |
 grep
 flag

## Source

- Repository: `url/picoctfsolutions-com-44d12ed1ee`
- Path: `https://picoctfsolutions.com/picoctf-2022-sleuthkit-apprentice`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-sleuthkit-apprentice

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
