# EasyCTF 2015: A Picture is Worth a Thousand Words (100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-557AE01C4CB7E99F`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/a-picture-is-worth-a-thousand-words/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/a-picture-is-worth-a-thousand-words/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym We are given a zip containing several files with random names such as yVtcAVSqX31NBNEf or xFchwoeIko36ZmTU. The first thing to do is call the file command on each to find out what kind of files we are dealing with: A lot of ASCII files containing random ASCII characters. Maybe there are other files except ASCII only files? We see a JPEG, lets grep for it! The flag, <REDACTED_FLAG>, is inside the picture:

## Concept

by polym We are given a zip containing several files with random names such as yVtcAVSqX31NBNEf or xFchwoeIko36ZmTU. The first thing to do is call the file command on each to find out what kind of files we are dealing with: A lot of ASCII files containing random ASCII characters. Maybe there are other files except ASCII only files? We see a JPEG, lets grep for it! The flag, <REDACTED_FLAG>, is inside the picture:

## Objective

Reproduce the documented solution for EasyCTF 2015: A Picture is Worth a Thousand Words (100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

by polym We are given a zip containing several files with random names such as yVtcAVSqX31NBNEf or xFchwoeIko36ZmTU. The first thing to do is call the file command on each to find out what kind of files we are dealing with: A lot of ASCII files containing random ASCII characters. Maybe there are other files except ASCII only files? We see a JPEG, lets grep for it! The flag, <REDACTED_FLAG>, is inside the picture:

```bash
file *
file * | head
02EGypzE5VkCbZB9: ASCII text, with very long lines
06cL1JpILiS48QoA: ASCII text, with very long lines
086lVtmY2jzPJbTi: ASCII text, with very long lines
08Du4VJdtpvC6MZy: ASCII text, with very long lines
[...]
zb0VNgbT8MrEZxXl: ASCII text, with very long lines
zbUrg2VOULBucFVg: ASCII text, with very long lines
zmPUxLoUMH9N2GdY: ASCII text, with very long lines
zmgiDg4NhouKpbDV: ASCII text, with very long lines
```

### analysis: Write-up (command 2)

by polym We are given a zip containing several files with random names such as yVtcAVSqX31NBNEf or xFchwoeIko36ZmTU. The first thing to do is call the file command on each to find out what kind of files we are dealing with: A lot of ASCII files containing random ASCII characters. Maybe there are other files except ASCII only files? We see a JPEG, lets grep for it! The flag, <REDACTED_FLAG>, is inside the picture:

```bash
file * | awk '{print $2}' | sort | uniq -c | sort -n
   1 Arhangel
   1 Bio-Rad
   1 Clarion
   1 JPEG
   1 Microsoft
   2 MGR
   4 Netpbm
 989 ASCII
```

### analysis: Write-up (command 3)

by polym We are given a zip containing several files with random names such as yVtcAVSqX31NBNEf or xFchwoeIko36ZmTU. The first thing to do is call the file command on each to find out what kind of files we are dealing with: A lot of ASCII files containing random ASCII characters. Maybe there are other files except ASCII only files? We see a JPEG, lets grep for it! The flag, <REDACTED_FLAG>, is inside the picture:

```bash
file * | grep 'JPEG'
UgeVjTlmZjNFvULk: JPEG image data, JFIF standard 1.01
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/a-picture-is-worth-a-thousand-words/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/a-picture-is-worth-a-thousand-words/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
