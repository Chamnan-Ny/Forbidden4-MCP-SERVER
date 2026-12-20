# VolgaCTF Quals CTF 2015: tlsb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFEC493F90A6CC69`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/stego/tlsb/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/tlsb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based no a writeup by whitehatters. Also can be read here. The title and hints of this task refer to hiding data in the least significant bit by applying a 2x3 matrix embedding to achieve storing 2 bpp - bits per pixel. The hints suggest to read a paper by Jessica Fridrich, but the most helpful paper is actually a paper by Andreas Westfeld. The latter paper is reference by the former, which tells us that the hint was to read the references of the former paper by Jessica Fridrich. In the section Matrix encoding, we read following: We try to retrieve the stored bits x1 and x2 from the least significant bits (lsb) of the red (a1), green (a2) and blue (r3) values. This i

## Concept

by polym This writeup is based no a writeup by whitehatters. Also can be read here. The title and hints of this task refer to hiding data in the least significant bit by applying a 2x3 matrix embedding to achieve storing 2 bpp - bits per pixel. The hints suggest to read a paper by Jessica Fridrich, but the most helpful paper is actually a paper by Andreas Westfeld. The latter paper is reference by the former, which tells us that the hint was to read the references of the former paper by Jessica Fridrich. In the section Matrix encoding, we read following: We try to retrieve the stored bits x1 and x2 from the least significant bits (lsb) of the red (a1), green (a2) and blue (r3) values. This i

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: tlsb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

by polym This writeup is based no a writeup by whitehatters. Also can be read here. The title and hints of this task refer to hiding data in the least significant bit by applying a 2x3 matrix embedding to achieve storing 2 bpp - bits per pixel. The hints suggest to read a paper by Jessica Fridrich, but the most helpful paper is actually a paper by Andreas Westfeld. The latter paper is reference by the former, which tells us that the hint was to read the references of the former paper by Jessica

```bash
+bash-4.3$ python2.7 tlsb-stego.py stego.png out.bin
```

**Expected:** output out.

### analysis: Write-up (command 2)

by polym This writeup is based no a writeup by whitehatters. Also can be read here. The title and hints of this task refer to hiding data in the least significant bit by applying a 2x3 matrix embedding to achieve storing 2 bpp - bits per pixel. The hints suggest to read a paper by Jessica Fridrich, but the most helpful paper is actually a paper by Andreas Westfeld. The latter paper is reference by the former, which tells us that the hint was to read the references of the former paper by Jessica

```bash
+bash-4.3$ file out.bin
out.bin: PNG image data, 1152 x 648, 8-bit/color RGB, non-interlaced
```

**Expected:** output out.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/stego/tlsb/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/tlsb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
