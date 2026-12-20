# Disk, disk, sleuth! picoCTF 2021 Solution - picoctf 2021 disk disk sleuth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F394AAF73649962`
> Repository: url/picoctfsolutions-com-5e4faeca72
> Original path: https://picoctfsolutions.com/picoctf-2021-disk-disk-sleuth
> Source: https://picoctfsolutions.com/picoctf-2021-disk-disk-sleuth
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

All we know is the file is called 'down-at-the-bottom.txt'. Use Sleuth Kit inode tools on dds2-alpine.flag.img.gz to find and read it.

## Concept

All we know is the file is called 'down-at-the-bottom.txt'. Use Sleuth Kit inode tools on dds2-alpine.flag.img.gz to find and read it.

## Objective

Apply the documented picoctf 2021 disk disk sleuth ii technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Use Sleuth Kit to find the flag in the disk image dds1-alpine.flag.img.gz.
- picoctf 2021 disk disk sleuth
- All we know is the file is called 'down-at-the-bottom.txt'. Use Sleuth Kit inode tools on dds2-alpine.flag.img.gz to find and read it.
- picoctf 2021 disk disk sleuth ii

## Tools

wget, sleuthkit, file

## Phases

### analysis: Recognize picoctf 2021 disk disk sleuth

Use Sleuth Kit to find the flag in the disk image dds1-alpine.flag.img.gz.

### exploitation: picoctf 2021 disk disk sleuth

Apply the documented picoctf 2021 disk disk sleuth technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/dds1-alpine.flag.img.gz
```

### analysis: picoctf 2021 disk disk sleuth (implementation 2)

Apply the documented picoctf 2021 disk disk sleuth technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 dds1-alpine.flag.img.gz

### analysis: Recognize picoctf 2021 disk disk sleuth ii

All we know is the file is called 'down-at-the-bottom.txt'. Use Sleuth Kit inode tools on dds2-alpine.flag.img.gz to find and read it.

### exploitation: picoctf 2021 disk disk sleuth ii

Apply the documented picoctf 2021 disk disk sleuth ii technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/dds2-alpine.flag.img.gz
```

### analysis: picoctf 2021 disk disk sleuth ii (implementation 2)

Apply the documented picoctf 2021 disk disk sleuth ii technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 dds2-alpine.flag.img.gz

## Source

- Repository: `url/picoctfsolutions-com-5e4faeca72`
- Path: `https://picoctfsolutions.com/picoctf-2021-disk-disk-sleuth`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-disk-disk-sleuth
- Source: https://picoctfsolutions.com/picoctf-2021-disk-disk-sleuth-ii

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
