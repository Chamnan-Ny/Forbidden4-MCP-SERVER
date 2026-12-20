# ASIS Quals CTF 2015: Blind

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2346B23066621AF`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/stego/blind/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/stego/blind/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym This write-up is based on a writeup by khack40. Using file, we see that we are given a xz-compressed file and uncompress it using unxz: Using stegsolve, we first see an airplane at the Alpha plane 0 values: Adding to that, we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting. Let's print all blue values by row using pixels.py: We can see that each row, except the first one, begins with 249 and ends with 248. The author encoded a brainloller program into the blue values. Here, a blue value 240 represents a brainloller pixel with RGB values (255,0,0), which is > in a brainfuck program. 241 represents a pixe

## Concept

by polym This write-up is based on a writeup by khack40. Using file, we see that we are given a xz-compressed file and uncompress it using unxz: Using stegsolve, we first see an airplane at the Alpha plane 0 values: Adding to that, we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting. Let's print all blue values by row using pixels.py: We can see that each row, except the first one, begins with 249 and ends with 248. The author encoded a brainloller program into the blue values. Here, a blue value 240 represents a brainloller pixel with RGB values (255,0,0), which is > in a brainfuck program. 241 represents a pixe

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Blind and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

by polym This write-up is based on a writeup by khack40. Using file, we see that we are given a xz-compressed file and uncompress it using unxz: Using stegsolve, we first see an airplane at the Alpha plane 0 values: Adding to that, we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting. Let's print all blue values by row using pixels.py: We can see that each row, except the first one, begins with 249 and ends with 248.

```bash
+bash-4.3$ file blind_40252205e1bb2c138442a10bd776417d
blind_40252205e1bb2c138442a10bd776417d: xz compressed data
+bash-4.3$ mv blind_40252205e1bb2c138442a10bd776417d{,.xz}
+bash-4.3$ unxz blind_40252205e1bb2c138442a10bd776417d.xz
+bash-4.3$ file blind_40252205e1bb2c138442a10bd776417d
blind_40252205e1bb2c138442a10bd776417d: PNG image data, 800 x 600, 8-bit/color RGBA, non-interlaced
```

**Expected:** we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting.

### analysis: Write-up (command 2)

by polym This write-up is based on a writeup by khack40. Using file, we see that we are given a xz-compressed file and uncompress it using unxz: Using stegsolve, we first see an airplane at the Alpha plane 0 values: Adding to that, we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting. Let's print all blue values by row using pixels.py: We can see that each row, except the first one, begins with 249 and ends with 248.

```bash
+bash-4.3$ python2.7 pixels.py blind_40252205e1bb2c138442a10bd776417d
242 242 242 [...] 244 244 248
249 243 240 [...] 244 244 248
249 243 243 [...] 242 242 248
```

**Expected:** we see an anomaly at the Blue plane 0 values: The airplane looks like a red herring, however the blue values seem to be interesting.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/stego/blind/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/stego/blind/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
