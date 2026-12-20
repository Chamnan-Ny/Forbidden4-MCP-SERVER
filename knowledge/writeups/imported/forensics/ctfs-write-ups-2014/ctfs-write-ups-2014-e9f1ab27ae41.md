# Pico CTF 2014 : Snapchat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDCF6D5FB976944D`
> Repository: ctfs/write-ups-2014
> Original path: pico-ctf-2014/forensics/snapcat-80/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/forensics/snapcat-80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Pico CTF 2014
**Difficulty:** 

## Description

We can start by trying strings on the file to see what it outputs The image seems to contain some pictures apparently. We can try to recover them with foremost We check the images in the output directory and one of them displays the flag i_can_has_cheezburger

## Concept

We can start by trying strings on the file to see what it outputs The image seems to contain some pictures apparently. We can try to recover them with foremost We check the images in the output directory and one of them displays the flag i_can_has_cheezburger

## Objective

Reproduce the documented solution for Pico CTF 2014 : Snapchat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

strings, file, foremost

## Phases

### analysis: Write-up

We can start by trying strings on the file to see what it outputs The image seems to contain some pictures apparently. We can try to recover them with foremost We check the images in the output directory and one of them displays the flag i_can_has_cheezburger

```bash
strings disk.img
PICTURES
driEEEE
ziEE
.
dniEEEE
niEE
..
dniEEEE
niEE
BILLY   JPG
driEEEE
riEE
LAG    JPG
driEEEE
riEE1
FUZZY   JPG
driEEEE
riEE8
PEW     JPG
driEEEE
riEE
PRECIOUSJPG
driEEEE
riEE
JFIF
```

**Expected:** outputs The image seems to contain some pictures apparently.

### analysis: Write-up (command 2)

We can start by trying strings on the file to see what it outputs The image seems to contain some pictures apparently. We can try to recover them with foremost We check the images in the output directory and one of them displays the flag i_can_has_cheezburger

```bash
foremost -v disk.img                                                                                                                                                                                    [master]
Foremost version 1.5.7 by Jesse Kornblum, Kris Kendall, and Nick Mikus
Audit File

Foremost started
Invocation: foremost -v disk.img
Output directory: output/
Configuration file: /etc/foremost.conf
Processing: disk.img
|------------------------------------------------------------------
File: disk.img
Length: 5 MB (5242880 bytes)

Num  Name (bs=512)         Size  File Offset     Comment

0:  00000057.jpg          89 KB           29184
1:  00000237.jpg          13 KB          121344
2:  00000265.jpg         172 KB          135680
3:  00000613.jpg          34 KB          313856
4:  00000685.jpg          56 KB          350720
*|
Finish: Sat Mar 12 13:48:30 2016

5 FILES EXTRACTED

jpg:= 5
------------------------------------------------------------------

Foremost finished
```

**Expected:** outputs The image seems to contain some pictures apparently.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pico-ctf-2014/forensics/snapcat-80/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/forensics/snapcat-80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
