# Operation Oni picoCTF 2022 Solution - picoctf 2022 operation oni

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1739138353AD049D`
> Repository: url/picoctfsolutions-com-7061db8e73
> Original path: https://picoctfsolutions.com/picoctf-2022-operation-oni
> Source: https://picoctfsolutions.com/picoctf-2022-operation-oni
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A disk image hides an SSH key in a .ssh directory. Use Sleuth Kit to find its inode, extract the key with icat, fix permissions, and use it to log into the remote box and read flag.txt.

## Concept

A disk image hides an SSH key in a .ssh directory. Use Sleuth Kit to find its inode, extract the key with icat, fix permissions, and use it to log into the remote box and read flag.txt.

## Objective

Apply the documented picoctf 2022 operation oni technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A disk image hides an SSH key in a .ssh directory. Use Sleuth Kit to find its inode, extract the key with icat, fix permissions, and use it to log into the remote box and read flag
- picoctf 2022 operation oni

## Tools

sleuthkit

## Phases

### analysis: Recognize picoctf 2022 operation oni

A disk image hides an SSH key in a .ssh directory. Use Sleuth Kit to find its inode, extract the key with icat, fix permissions, and use it to log into the remote box and read flag.txt.

### exploitation: picoctf 2022 operation oni

Apply the documented picoctf 2022 operation oni technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 disk.img.gz

### analysis: picoctf 2022 operation oni (implementation 2)

Apply the documented picoctf 2022 operation oni technique with challenge-specific parameters and inspect the result.

**Expected:** mmls
 disk.img

### analysis: picoctf 2022 operation oni (implementation 3)

Apply the documented picoctf 2022 operation oni technique with challenge-specific parameters and inspect the result.

**Expected:** fls
 -r
 -o
 
 disk.img
 |
 grep
 -i
 ssh

## Source

- Repository: `url/picoctfsolutions-com-7061db8e73`
- Path: `https://picoctfsolutions.com/picoctf-2022-operation-oni`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-operation-oni

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
