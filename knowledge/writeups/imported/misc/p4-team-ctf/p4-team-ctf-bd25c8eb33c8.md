# opm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1EF3FF0FDE5B0184`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/opm/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/opm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

ENG PL In this task, we got only an image - so the first step was probably solving a stegano task. Using Stegsolve, we quickly see that least significant bits of all three channels (R,G,B) contain semi-random data on top of the image, and are totally black on the bottom. Extracting data from those channels (also using Stegsolve), we see that first two bytes are "PK" - a zip file signature. After unzipping the file, we get a single file called "STMFD SP!, {R11,LR}". We recognize it as an ARM assembly instruction. The file contained hexdump of another file in form: interesting. After creating a new file containing the second column concatenated and unhexed (in little endian), we got an ARM bin

## Concept

ENG PL In this task, we got only an image - so the first step was probably solving a stegano task. Using Stegsolve, we quickly see that least significant bits of all three channels (R,G,B) contain semi-random data on top of the image, and are totally black on the bottom. Extracting data from those channels (also using Stegsolve), we see that first two bytes are "PK" - a zip file signature. After unzipping the file, we get a single file called "STMFD SP!, {R11,LR}". We recognize it as an ARM assembly instruction. The file contained hexdump of another file in form: interesting. After creating a new file containing the second column concatenated and unhexed (in little endian), we got an ARM bin

## Objective

Reproduce the documented solution for opm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- OPM (Misc, 3p)
- OPM (Misc, 3p) (command 2)
- OPM (Misc, 3p) (command 3)

## Tools

python, file, radare2

## Phases

### analysis: OPM (Misc, 3p)

ENG PL In this task, we got only an image - so the first step was probably solving a stegano task. Using Stegsolve, we quickly see that least significant bits of all three channels (R,G,B) contain semi-random data on top of the image, and are totally black on the bottom. Extracting data from those channels (also using Stegsolve), we see that first two bytes are "PK" - a zip file signature. After unzipping the file, we get a single file called "STMFD SP!, {R11,LR}". We recognize it as an ARM asse

Documented artifact:
aa109c60 e92d4800
aa109c64 e28db004
aa109c68 e24dd018
aa109c6c e50b0010
aa109c70 e50b1014
aa109c74 e50b2018
...

**Expected:** we see that first two bytes are "PK" - a zip file signature.

### analysis: OPM (Misc, 3p) (command 2)

ENG PL In this task, we got only an image - so the first step was probably solving a stegano task. Using Stegsolve, we quickly see that least significant bits of all three channels (R,G,B) contain semi-random data on top of the image, and are totally black on the bottom. Extracting data from those channels (also using Stegsolve), we see that first two bytes are "PK" - a zip file signature. After unzipping the file, we get a single file called "STMFD SP!, {R11,LR}". We recognize it as an ARM asse

Documented artifact:
c7c:    e51b3050     ldr    r3, [fp, #-80]    ; 0xffffffb0
     c80:    e3e0101a     mvn    r1, #26
     c84:    e0030391     mul    r3, r1, r3
     c88:    e0822003     add    r2, r2, r3

**Expected:** we see that first two bytes are "PK" - a zip file signature.

### analysis: OPM (Misc, 3p) (command 3)

ENG PL In this task, we got only an image - so the first step was probably solving a stegano task. Using Stegsolve, we quickly see that least significant bits of all three channels (R,G,B) contain semi-random data on top of the image, and are totally black on the bottom. Extracting data from those channels (also using Stegsolve), we see that first two bytes are "PK" - a zip file signature. After unzipping the file, we get a single file called "STMFD SP!, {R11,LR}". We recognize it as an ARM asse

Documented artifact:
c7c - load byte from password at position 80
c80 - r1=26
c84 - r3=r1*r3
c88 - r2+=r3

**Expected:** we see that first two bytes are "PK" - a zip file signature.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/opm/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/opm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
