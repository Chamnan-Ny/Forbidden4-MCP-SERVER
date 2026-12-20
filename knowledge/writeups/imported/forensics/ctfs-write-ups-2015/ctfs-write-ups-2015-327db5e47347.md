# EasyCTF 2015: Liar (50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70D3A8EA26C8AB90`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/liar/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/liar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: First, we determine what the given file named secret is all about: secret is a zip archive, which we extract using 7z to get a file named secret.png: Though the file name implies a PNG, file tells otherwise. Therefore, we open secret.png using a hexedit, e.g. hexedit: We can see the PNG typical CHUNK named IHDR, which implies that this file is indeed a PNG. Why does file tells us otherwise? Well file works by looking at file signatures, which mostly consist of the start of a file, namely the header, and the end of a file - the footer. PNGs always begin with the hexadecimal characters 89 50 4E 47 0D 0A 1A 0A and if file sees these bytes in

## Concept

by polym This writeup is based on following writeups: First, we determine what the given file named secret is all about: secret is a zip archive, which we extract using 7z to get a file named secret.png: Though the file name implies a PNG, file tells otherwise. Therefore, we open secret.png using a hexedit, e.g. hexedit: We can see the PNG typical CHUNK named IHDR, which implies that this file is indeed a PNG. Why does file tells us otherwise? Well file works by looking at file signatures, which mostly consist of the start of a file, namely the header, and the end of a file - the footer. PNGs always begin with the hexadecimal characters 89 50 4E 47 0D 0A 1A 0A and if file sees these bytes in

## Objective

Reproduce the documented solution for EasyCTF 2015: Liar (50) and recover the flag.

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

by polym This writeup is based on following writeups: First, we determine what the given file named secret is all about: secret is a zip archive, which we extract using 7z to get a file named secret.png: Though the file name implies a PNG, file tells otherwise. Therefore, we open secret.png using a hexedit, e.g. hexedit: We can see the PNG typical CHUNK named IHDR, which implies that this file is indeed a PNG. Why does file tells us otherwise? Well file works by looking at file signatures, which

```bash
file secret
secret: Zip archive data, at least v2.0 to extract
```

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: First, we determine what the given file named secret is all about: secret is a zip archive, which we extract using 7z to get a file named secret.png: Though the file name implies a PNG, file tells otherwise. Therefore, we open secret.png using a hexedit, e.g. hexedit: We can see the PNG typical CHUNK named IHDR, which implies that this file is indeed a PNG. Why does file tells us otherwise? Well file works by looking at file signatures, which

```bash
7z x secret -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Processing archive: secret

Extracting  secret.png
Extracting  __MACOSX
Extracting  __MACOSX/._secret.png

Everything is Ok

Folders: 1
Files: 2
Size:       22141902
Compressed: 2223574
cd out
file secret.png
secret.png: data
```

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: First, we determine what the given file named secret is all about: secret is a zip archive, which we extract using 7z to get a file named secret.png: Though the file name implies a PNG, file tells otherwise. Therefore, we open secret.png using a hexedit, e.g. hexedit: We can see the PNG typical CHUNK named IHDR, which implies that this file is indeed a PNG. Why does file tells us otherwise? Well file works by looking at file signatures, which

```bash
echo '89504e47' > secret.xxd
xxd -p secret.png >> secret.xxd
xxd -r -p secret.xxd > fixed.png
md5 fixed.png
71cfff64865db14a0868a5b48a2e23c8  fixed.png
file fixed.png
fixed.png: PNG image data, 2631 x 2800, 8-bit/color RGB, non-interlaced
pngcrush -ow fixed.png # to make the resulting png smaller - just for this repo 21 MB vs 1.7MB
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/liar/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/liar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
