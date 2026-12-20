# forensics 100 keep calm and ctf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37A48F5D3EAC00EC`
> Repository: p4-team/ctf
> Original path: 2015-09-16-csaw/forensics_100_keep_calm_and_ctf/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/forensics_100_keep_calm_and_ctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2015 09 16 CSAW
**Difficulty:** 

## Description

My friend sends me pictures before every ctf. He told me this one was special. Note: this flag doesn't follow the "<REDACTED_FLAG>" format

## Concept

My friend sends me pictures before every ctf. He told me this one was special. Note: this flag doesn't follow the "<REDACTED_FLAG>" format

## Objective

Reproduce the documented solution for forensics 100 keep calm and ctf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL Version
- ENG Version

## Tools

file

## Phases

### analysis: PL Version

for ENG version scroll down Pierwszą rzeczą jaką robimy w takich sytuacjach jest przejrzenie hexdumpu, tak na wszelki wypadek. Może na końcu jest dopisany jeszcze jeden plik np. .zip albo .png z flagą. Zrobiliśmy to poleceniem xxd img.jpg | less. I mamy następną flagę.

Documented artifact:
0000000: ffd8 ffe0 0010 4a46 4946 0001 0101 0048  ......JFIF.....H
0000010: 0048 0000 ffe1 0058 4578 6966 0000 4d4d  .H.....XExif..MM
0000020: 002a 0000 0008 0003 0128 0003 0000 0001  .*.......(......
0000030: 0002 0000 0213 0003 0000 0001 0001 0000  ................
0000040: 8298 0002 0000 001d 0000 0032 0000 0000  ...........2....
0000050: 6831 6431 6e67 5f69 6e5f 346c 6d30 7374  h1d1ng_in_4lm0st
0000060: 5f70 6c61 316e 5f73 6967 6837 0000 ffdb  _pla1n_sigh7....

### analysis: ENG Version

The first thing we do in similar cases is to look inside the hexdump of the file, just in case. Sometimes there can be another file appended or archive with flag. We did it with xxd img.jpg | less.

Documented artifact:
0000000: ffd8 ffe0 0010 4a46 4946 0001 0101 0048  ......JFIF.....H
0000010: 0048 0000 ffe1 0058 4578 6966 0000 4d4d  .H.....XExif..MM
0000020: 002a 0000 0008 0003 0128 0003 0000 0001  .*.......(......
0000030: 0002 0000 0213 0003 0000 0001 0001 0000  ................
0000040: 8298 0002 0000 001d 0000 0032 0000 0000  ...........2....
0000050: 6831 6431 6e67 5f69 6e5f 346c 6d30 7374  h1d1ng_in_4lm0st
0000060: 5f70 6c61 316e 5f73 6967 6837 0000 ffdb  _pla1n_sigh7....

## Source

- Repository: `p4-team/ctf`
- Path: `2015-09-16-csaw/forensics_100_keep_calm_and_ctf/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-09-16-csaw/forensics_100_keep_calm_and_ctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
