# CC : Steganography CTF write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CF4E28E5EC5EEEB`
> Repository: GohEeEn/TryHackMe-Write-Up
> Original path: ccstego/README.md
> Source: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/ccstego/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

Steganography is the practice of concealing a file message, image or video within anothers. It is used to deliver messages without authorized person to find it out. The file format involved be : 1. Images JPEG file PNG file 2. Audio WAV file One thing to point out is that all the following tools are operated on linux, thus _basic linux and bash knowledge is required_. There can be couple available solution to the same question, but take notes of the acceptable solution length (ie. no. of * on the question's placeholder)

## Concept

Steganography is the practice of concealing a file message, image or video within anothers. It is used to deliver messages without authorized person to find it out. The file format involved be : 1. Images JPEG file PNG file 2. Audio WAV file One thing to point out is that all the following tools are operated on linux, thus _basic linux and bash knowledge is required_. There can be couple available solution to the same question, but take notes of the acceptable solution length (ie. no. of * on the question's placeholder)

## Objective

Reproduce the documented solution for CC : Steganography CTF write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [Task 2] Steghide
- [Task 3] [zsteg](https://github.com/zed-0xff/zsteg)
- [Task 4] [Exiftool](https://github.com/exiftool/exiftool)
- [Task 5] [Stegoveritas](https://github.com/bannsec/stegoVeritas)

## Tools

python, strings, file, exiftool, steghide, zsteg

## Phases

### analysis: [Task 2] Steghide

Steghide is a steganography tool that allows you to cover up confidential records inside a picture or sound record with a passphrase. Support formats are BMP and JPEG for images, AU and WAV for sound groups. Most of the solutions below can be found by reviewing the software documentation with command

```bash
man steghide
```

### analysis: [Task 3] [zsteg](https://github.com/zed-0xff/zsteg)

Zsteg is just similar to steghide, while it supports PNG image file format instead of JPEG. Most of the solutions below can be found by reading their usage documentation, with command

```bash
zsteg -h
```

### analysis: [Task 4] [Exiftool](https://github.com/exiftool/exiftool)

Exiftool is a CLI tool written in Perl, that allows you to read, write or create meta information in a variety of file format, inclding PDF, MP4 and JPEG. Its documentation can be found with command :

```bash
man exiftool
```

### analysis: [Task 5] [Stegoveritas](https://github.com/bannsec/stegoVeritas)

Stegoveritas is a general steganography tool written in Python, which support almost every image file format, and be able to extract all types of embedded data within. Also, it has other features like color correcting images. Documentation about this tool can be found by using command

```bash
stegoveritas -h
```

## Source

- Repository: `GohEeEn/TryHackMe-Write-Up`
- Path: `ccstego/README.md`
- Commit: `7cdb35f8e325d6bab1fec3912b81348ce6f0aebc`
- URL: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/ccstego/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
