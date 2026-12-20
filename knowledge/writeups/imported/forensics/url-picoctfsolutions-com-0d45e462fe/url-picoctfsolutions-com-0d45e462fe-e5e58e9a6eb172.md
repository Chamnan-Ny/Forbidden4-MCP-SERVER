# Sleuthkit Intro picoCTF 2022 Solution - picoctf 2022 sleuthkit intro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91EB687DEC0E7CB6`
> Repository: url/picoctfsolutions-com-0d45e462fe
> Original path: https://picoctfsolutions.com/picoctf-2022-sleuthkit-intro
> Source: https://picoctfsolutions.com/picoctf-2022-sleuthkit-intro
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Given a disk image, run mmls to determine the Linux partition size. Provide that number to the checker service to receive the flag.

## Concept

Given a disk image, run mmls to determine the Linux partition size. Provide that number to the checker service to receive the flag.

## Objective

Apply the documented picoctf 2022 sleuthkit intro technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Given a disk image, run mmls to determine the Linux partition size. Provide that number to the checker service to receive the flag.
- picoctf 2022 sleuthkit intro

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2022 sleuthkit intro

Given a disk image, run mmls to determine the Linux partition size. Provide that number to the checker service to receive the flag.

### exploitation: picoctf 2022 sleuthkit intro

Apply the documented picoctf 2022 sleuthkit intro technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 disk.img.gz

### analysis: picoctf 2022 sleuthkit intro (implementation 2)

Apply the documented picoctf 2022 sleuthkit intro technique with challenge-specific parameters and inspect the result.

**Expected:** mmls
 disk.img

### analysis: picoctf 2022 sleuthkit intro (implementation 3)

Apply the documented picoctf 2022 sleuthkit intro technique with challenge-specific parameters and inspect the result.

```bash
nc
 saturn.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-0d45e462fe`
- Path: `https://picoctfsolutions.com/picoctf-2022-sleuthkit-intro`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-sleuthkit-intro

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
