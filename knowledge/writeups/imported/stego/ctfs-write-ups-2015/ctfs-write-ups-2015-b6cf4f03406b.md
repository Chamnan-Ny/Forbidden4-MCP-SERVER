# Th3Jackers CTF 2015: Ultimate Steg

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F993FEE3F7AE002B`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/stegano/steg300/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by bannsecurity. We are given a gif: Using binwalk, we see that it contains a zip containing several other pictures in jpg and png format: We extract the zip using foremost: The first picture 1.png has trailing data (3tKdX): The second picture 2.jpg tells us to use another method: We have to apply outguess on 2.jpg to receive another hidden message (N0LWF): The third picture 3.jpg seems to contain a lot of Zip archive data, which we again extract using foremost: We get another piece of the puzzle, (3RlZ30=). Looks like a base64 encoded string? Running exiftool on 4.jpg, we get the fourth piece, ZmxhZ, from the Artist exif field: Trailing data in th

## Concept

by polym This writeup is based on a writeup by bannsecurity. We are given a gif: Using binwalk, we see that it contains a zip containing several other pictures in jpg and png format: We extract the zip using foremost: The first picture 1.png has trailing data (3tKdX): The second picture 2.jpg tells us to use another method: We have to apply outguess on 2.jpg to receive another hidden message (N0LWF): The third picture 3.jpg seems to contain a lot of Zip archive data, which we again extract using foremost: We get another piece of the puzzle, (3RlZ30=). Looks like a base64 encoded string? Running exiftool on 4.jpg, we get the fourth piece, ZmxhZ, from the Artist exif field: Trailing data in th

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: Ultimate Steg and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, binwalk, exiftool, foremost

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by bannsecurity. We are given a gif: Using binwalk, we see that it contains a zip containing several other pictures in jpg and png format: We extract the zip using foremost: The first picture 1.png has trailing data (3tKdX): The second picture 2.jpg tells us to use another method: We have to apply outguess on 2.jpg to receive another hidden message (N0LWF): The third picture 3.jpg seems to contain a lot of Zip archive data, which we again extract using

```bash
binwalk 61b94d373df24a669390bf5cc31090ac | igrep -v Zlib
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             GIF image data, version "89a", 189 x 188
77499         0x12EBB         Zip archive data, at least v2.0 to extract, compressed size: 71435,  uncompressed size: 71543, name: "1.png"
148969        0x245E9         Zip archive data, at least v2.0 to extract, compressed size: 2720,  uncompressed size: 2880, name: "2.jpg"
151724        0x250AC         Zip archive data, at least v2.0 to extract, compressed size: 13980,  uncompressed size: 101684, name: "3.jpg"
165739        0x2876B         Zip archive data, at least v2.0 to extract, compressed size: 6875,  uncompressed size: 7019, name: "4.jpg"
172649        0x2A269         Zip archive data, at least v2.0 to extract, compressed size: 20250,  uncompressed size: 21072, name: "5.jpg"
192934        0x2F1A6         Zip archive data, at least v2.0 to extract, compressed size: 3552,  uncompressed size: 3693, name: "6.jpg"
196521        0x2FFA9         Zip archive data, at least v1.0 to extract, compressed size: 947,  uncompressed size: 947, name: "strange_file.png"
197882        0x304FA         End of Zip archive
```

**Expected:** $ python2.7 permutations.py
[...]
<REDACTED_FLAG>
[...]

### analysis: Write-up (command 2)

by polym This writeup is based on a writeup by bannsecurity. We are given a gif: Using binwalk, we see that it contains a zip containing several other pictures in jpg and png format: We extract the zip using foremost: The first picture 1.png has trailing data (3tKdX): The second picture 2.jpg tells us to use another method: We have to apply outguess on 2.jpg to receive another hidden message (N0LWF): The third picture 3.jpg seems to contain a lot of Zip archive data, which we again extract using

```bash
foremost 61b94d373df24a669390bf5cc31090ac
tree output
output/
├── audit.txt
├── gif
│   └── 00000000.gif
└── zip
    └── 00000151.zip

2 directories, 3 files
7z x 00000151.zip -oout
cd out
ls -1
1.png
2.jpg
3.jpg
4.jpg
5.jpg
6.jpg
strange_file.png
file *
1.png:            PNG image data, 187 x 186, 8-bit/color RGB, non-interlaced
2.jpg:            JPEG image data, JFIF standard 1.01
3.jpg:            JPEG image data, JFIF standard 1.01, comment: "CREATOR: gd-jpeg v1.0 (using IJ"
4.jpg:            JPEG image data, JFIF standard 1.01
5.jpg:            JPEG image data, JFIF standard 1.01
6.jpg:            JPEG image data, JFIF standard 1.01, comment: "CREATOR: gd-jpeg v1.0 (using IJ"
strange_file.png: data
```

**Expected:** $ python2.7 permutations.py
[...]
<REDACTED_FLAG>
[...]

### analysis: Write-up (command 3)

by polym This writeup is based on a writeup by bannsecurity. We are given a gif: Using binwalk, we see that it contains a zip containing several other pictures in jpg and png format: We extract the zip using foremost: The first picture 1.png has trailing data (3tKdX): The second picture 2.jpg tells us to use another method: We have to apply outguess on 2.jpg to receive another hidden message (N0LWF): The third picture 3.jpg seems to contain a lot of Zip archive data, which we again extract using

```bash
outguess -r 2.jpg 2txt
Reading 2.jpg....
Extracting usable bits:   2315 bits
Steg retrieve: seed: 32, len: 16
cat 2txt
N0LWF
Dont stop
```

**Expected:** $ python2.7 permutations.py
[...]
<REDACTED_FLAG>
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/stegano/steg300/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
