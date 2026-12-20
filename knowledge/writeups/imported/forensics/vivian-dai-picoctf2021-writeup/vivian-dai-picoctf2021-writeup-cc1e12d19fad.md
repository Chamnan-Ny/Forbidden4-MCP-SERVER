# Disk, disk, sleuth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C8DB3759BB0F64E`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Forensics/Disk, disk, sleuth!/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Disk,%20disk,%20sleuth!/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Use srch_strings from the sleuthkit and some terminal-fu to find a flag in this disk image: dds1-alpine.flag.img.gz

## Concept

Use srch_strings from the sleuthkit and some terminal-fu to find a flag in this disk image: dds1-alpine.flag.img.gz

## Objective

Reproduce the documented solution for Disk, disk, sleuth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

strings, file, sleuthkit

## Phases

### analysis: Approach

Ok for an 100+ pointer question, this was way too easy. The first hint asks if you've ever used file to determine what a file was. I thought this might mean the file extension had been changed to be misleading. file dds1-alpine.flag.img.gz gave: dds1-alpine.flag.img.gz: gzip compressed data, was "dds1-alpine.flag.img", last modified: Tue Mar 16 00:19:51 2021, from Unix, original size modulo 2^32 134217728 Ok very interesting, it's actually a gzip file meaning the extension is correct. We can unz

**Expected:** ffffffff81399ccf t pirq_pico_get
ffffffff81399cee t pirq_pico_set
ffffffff820adb46 t pico_router_probe
  SAY <REDACTED_FLAG>

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Forensics/Disk, disk, sleuth!/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Disk,%20disk,%20sleuth!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
