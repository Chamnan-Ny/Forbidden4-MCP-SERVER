# Sharif University CTF 2016 : We lost the Fashion Flag!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02EA46CDECCE2541`
> Repository: ctfs/write-ups-2016
> Original path: su-ctf-2016/forensics/we-lost-the-fashion-flag-100/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/su-ctf-2016/forensics/we-lost-the-fashion-flag-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Su CTF 2016
**Difficulty:** 

## Description

by Jashan Bhoora We are given a single file for the challenge: fashion.tar.gz Seems to be pretty standard, so I decompress it (tar xvzf fashion.tar.gz), yielding another archive called sharif_tasks.tgz and a file called fashion.model I decided to look at the fashion.model file first. Opening it in ghex, it seems to contain hundreds of JSON style entries, and some random bytes filling the end of the file. The most useful part is the header of the file, which mentions "FemtoZip". A quick search for femtozip leads me to a Github Repository, that explains that FemtoZip is "a 'shared dictionary' compression library optimized for small documents that may not compress well with traditional tools su

## Concept

by Jashan Bhoora We are given a single file for the challenge: fashion.tar.gz Seems to be pretty standard, so I decompress it (tar xvzf fashion.tar.gz), yielding another archive called sharif_tasks.tgz and a file called fashion.model I decided to look at the fashion.model file first. Opening it in ghex, it seems to contain hundreds of JSON style entries, and some random bytes filling the end of the file. The most useful part is the header of the file, which mentions "FemtoZip". A quick search for femtozip leads me to a Github Repository, that explains that FemtoZip is "a 'shared dictionary' compression library optimized for small documents that may not compress well with traditional tools su

## Objective

Reproduce the documented solution for Sharif University CTF 2016 : We lost the Fashion Flag! and recover the flag.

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

by Jashan Bhoora We are given a single file for the challenge: fashion.tar.gz Seems to be pretty standard, so I decompress it (tar xvzf fashion.tar.gz), yielding another archive called sharif_tasks.tgz and a file called fashion.model I decided to look at the fashion.model file first. Opening it in ghex, it seems to contain hundreds of JSON style entries, and some random bytes filling the end of the file. The most useful part is the header of the file, which mentions "FemtoZip". A quick search fo

```bash
file fashion.tar.gz
fashion.tar.gz: gzip compressed data, from Unix, last modified: Thu Feb  4 18:22:33 2016
```

**Expected:** output.

### analysis: Write-up (command 2)

by Jashan Bhoora We are given a single file for the challenge: fashion.tar.gz Seems to be pretty standard, so I decompress it (tar xvzf fashion.tar.gz), yielding another archive called sharif_tasks.tgz and a file called fashion.model I decided to look at the fashion.model file first. Opening it in ghex, it seems to contain hundreds of JSON style entries, and some random bytes filling the end of the file. The most useful part is the header of the file, which mentions "FemtoZip". A quick search fo

```bash
file sharif_tasks.tgz
sharif_tasks.tgz: gzip compressed data, from Unix, last modified: Mon Dec 21 09:19:30 2015
```

**Expected:** output.

### analysis: Write-up (command 3)

by Jashan Bhoora We are given a single file for the challenge: fashion.tar.gz Seems to be pretty standard, so I decompress it (tar xvzf fashion.tar.gz), yielding another archive called sharif_tasks.tgz and a file called fashion.model I decided to look at the fashion.model file first. Opening it in ghex, it seems to contain hundreds of JSON style entries, and some random bytes filling the end of the file. The most useful part is the header of the file, which mentions "FemtoZip". A quick search fo

```bash
file fashion.model
fashion.model: data
```

**Expected:** output.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `su-ctf-2016/forensics/we-lost-the-fashion-flag-100/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/su-ctf-2016/forensics/we-lost-the-fashion-flag-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
