# Creating Deleted File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B36564874F3FCFFC`
> Repository: url/www-nist-gov-2ee113d38f
> Original path: https://www.nist.gov/system/files/documents/2017/05/08/aafs-feb-2012-dfr-lyle.pdf
> Source: https://www.nist.gov/system/files/documents/2017/05/08/aafs-feb-2012-dfr-lyle.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Aafs Feb 2012 Dfr Lyle.pdf
**Difficulty:** 

## Description

1. Create ﬁles A, B1 & C 2. Un-­‐mount, image & remount 3. Append B2 to B1

## Concept

1. Create ﬁles A, B1 & C 2. Un-­‐mount, image & remount 3. Append B2 to B1

## Objective

Reproduce the documented solution for Creating Deleted File and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Metadata
- Create a File
- Append to a File
- 05

## Tools

file

## Phases

### analysis: Metadata

Feb 23, 2012 AAFS -­‐-­‐ Atlanta, GA 12

**Expected:** dd bs=512 count=8 skip=98430 if=dfr-05-braid-fat.dd | hexdump -C | more
00000400 46 41 54 33 32 20 20 20 20 20 20 08 00 00 00 00 |FAT32 .....|
...
00000410 00 00 00 00 00 00 9c 9c 4b 3f 00 00 00 00 00 00 |........K?......|
...
00000420 41 41 00 6c 00 67 00 6f 00 6c 00 0f 00 27 2e 00 |A
A.l.g.o.l...'..
|
...
00000430 74 00 78 00 74 00 00 00 ff ff 00 00 ff ff ff ff |
t.x.t
...........|
...
00000440 41 4c 47 4f 4c 20 20 20 54 58 54 20 00 00 99 9d |ALGOL TXT ....|
...
00000450 4b 3f 21 26 00 00 20 10 21 26 04 00 00 04 00 00 |K?!&.. .!&......|
...
00000460 e5 42 00 65 00 6c 00 6c 00 61 00 0f 00 10 74 00 |.
B.e.l.l.a....t.
|
...
00000470 72 00 69 00 78 00 2e 00 74 00 00 00 78 00 74 00 |
r.i.x...t...x.t
.|
...
00000480 e5 45 4c 4c 41 54 7e 31 54 58 54 20 00 00 99 9d |
.ELLAT~1TXT
....|
...
00000490 4b 3f 22 26 00 00 a0 69 e4 38 05 00 00 08 00 00 |K?"&...i.8......|
...
000004a0 e5 43 00 61 00 6e 00 6f 00 70 00 0f 00 ce 75 00 |
.C.a.n.o.p....u.
|
...
000004b0 73 00 2e 00 74 00 78 00 74 00 00 00 00 00 ff ff |
s...t.x.t
.......|
...
000004c0 e5 41 4e 4f 50 55 53 20 54 58 54 20 00 00 99 9d |
.ANOPUS TXT
....|
...
000004d0 4b 3f 22 24 00 00 a0 71 5d 28 06 00 00 08 00 00 |K?"$...q](......|
...
0

### analysis: Create a File

Feb 23, 2012 AAFS -­‐-­‐ Atlanta, GA 13

**Expected:** *
...
00000200 0a 44 46 52 0a 46 69 6c 65 20 41 6c 67 6f 6c 2e |.
DFR.File Algol
.|
...
00000210 74 78 74 20 70 61 74 68 20 72 6f 6f 74 0a 00 2b |txt path root..+|
...
00000220 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b |++++++++++++++++|
...
*
...
000003f0 2b 2b 2b 2b 0a 41 6c 67 6f 6c 2e 74 78 74 0a 00 |++++.Algol.txt..|
...
00000400 0a 44 46 52 0a 42 6c 6f 63 6b 20 30 30 30 30 31 |.
DFR.Block 00001
|
...
00000410 20 53 65 67 6d 65 6e 74 20 30 30 31 20 66 69 6c | Segment 001 fil|
...
00000420 65 20 41 6c 67 6f 6c 2e 74 78 74 20 70 61 74 68 |e Algol.txt path|
...
00000430 20 72 6f 6f 74 0a 00 2b 2b 2b 2b 2b 2b 2b 2b 2b | root..+++++++++|
...
00000440 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b |++++++++++++++++|
...
*
...
000005f0 2b 2b 2b 2b 0a 41 6c 67 6f 6c 2e 74 78 74 0a 00 |++++.Algol.txt..|

### analysis: Append to a File

Feb 23, 2012 AAFS -­‐-­‐ Atlanta, GA 14

**Expected:** 00000600 0a 44 46 52 0a 46 69 6c 65 20 42 65 6c 6c 61 74 |.
DFR.File Bellat
|
...
00000610 72 69 78 2e 74 78 74 20 70 61 74 68 20 72 6f 6f |rix.txt path roo|
...
00000800 0a 44 46 52 0a 42 6c 6f 63 6b 20 30 30 30 30 31 |.
DFR.Block 00001
|
...
00000810 20 53 65 67 6d 65 6e 74 20 30 30 31 20 66 69 6c |
Segment 001
fil|
...
O O O
...
00000e00 0a 44 46 52 0a 42 6c 6f 63 6b 20 30 30 30 30 32 |.
DFR.Block 00002
|
...
00000e10 20 53 65 67 6d 65 6e 74 20 30 30 32 20 66 69 6c |
Segment 002
fil|
...
00000e20 65 20 42 65 6c 6c 61 74 72 69 78 2e 74 78 74 20 |e Bellatrix.txt |
...
00000e30 70 61 74 68 20 72 6f 6f 74 0a 00 2b 2b 2b 2b 2b |path root..+++++|
...
00000e40 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b 2b |++++++++++++++++|

### analysis: 05

Feb 23, 2012 AAFS -­‐-­‐ Atlanta, GA 18

**Expected:** File 98436 - 98436 (1) root Algol.txt
...
Block 98437 - 98437 (1) root Algol.txt
...
File 98438 - 98438 (1) root Bellatrix.txt
...
Block 98439 - 98439 (1) root Bellatrix.txt
...
File 98440 - 98440 (1) root Canopus.txt
...
Block 98441 - 98441 (1) root Canopus.txt
...
Block 98442 - 98443 (2) root Bellatrix.txt
...
Block 98444 - 98445 (2) root Canopus.txt
...
File 98446 - 98446 (1) root Denebola.TXT
...
Block 98447 - 98447 (1) root Denebola.TXT

## Source

- Repository: `url/www-nist-gov-2ee113d38f`
- Path: `https://www.nist.gov/system/files/documents/2017/05/08/aafs-feb-2012-dfr-lyle.pdf`
- Commit: ``
- URL: https://www.nist.gov/system/files/documents/2017/05/08/aafs-feb-2012-dfr-lyle.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
