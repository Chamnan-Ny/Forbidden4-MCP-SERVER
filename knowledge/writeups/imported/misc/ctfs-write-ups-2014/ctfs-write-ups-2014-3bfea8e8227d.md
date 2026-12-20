# D-CTF 2014: Misc 300 – LooL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F991960BCDB34875`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/misc-300/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

For this challenge, only an image is provided. However, inspecting the challenge page’s source code, we find this HTML comment: That looks like base64. Let’s see what it decodes to: The resulting comment.png file looks like this: Let’s check its EXIF data: That Dctf entry with value <REDACTED_HASH> looks interesting, but it isn’t the flag. Googling it reveals that it is the MD5 hash of the string brainloller. _Brainloller_ is a visual dialect of the _brainfuck_ programming language. What if comment.png is a Brainloller program? Using an open-source Brainloller implementation we find out the image translates to the following brainfuck program: This program prints the flag you

## Concept

For this challenge, only an image is provided. However, inspecting the challenge page’s source code, we find this HTML comment: That looks like base64. Let’s see what it decodes to: The resulting comment.png file looks like this: Let’s check its EXIF data: That Dctf entry with value <REDACTED_HASH> looks interesting, but it isn’t the flag. Googling it reveals that it is the MD5 hash of the string brainloller. _Brainloller_ is a visual dialect of the _brainfuck_ programming language. What if comment.png is a Brainloller program? Using an open-source Brainloller implementation we find out the image translates to the following brainfuck program: This program prints the flag you

## Objective

Reproduce the documented solution for D-CTF 2014: Misc 300 – LooL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, exiftool

## Phases

### analysis: Write-up

For this challenge, only an image is provided. However, inspecting the challenge page’s source code, we find this HTML comment: That looks like base64. Let’s see what it decodes to: The resulting comment.png file looks like this: Let’s check its EXIF data: That Dctf entry with value <REDACTED_HASH> looks interesting, but it isn’t the flag. Googling it reveals that it is the MD5 hash of the string brainloller. _Brainloller_ is a visual dialect of the _brainfuck_ programming langu

Documented artifact:

**Expected:** reveals that it is the MD5 hash of the string brainloller.

### analysis: Write-up (command 2)

For this challenge, only an image is provided. However, inspecting the challenge page’s source code, we find this HTML comment: That looks like base64. Let’s see what it decodes to: The resulting comment.png file looks like this: Let’s check its EXIF data: That Dctf entry with value <REDACTED_HASH> looks interesting, but it isn’t the flag. Googling it reveals that it is the MD5 hash of the string brainloller. _Brainloller_ is a visual dialect of the _brainfuck_ programming langu

```bash
base64 --decode  comment

file comment
comment: PNG image data, 28 x 20, 8-bit/color RGB, non-interlaced

mv comment comment.png
```

**Expected:** reveals that it is the MD5 hash of the string brainloller.

### analysis: Write-up (command 3)

For this challenge, only an image is provided. However, inspecting the challenge page’s source code, we find this HTML comment: That looks like base64. Let’s see what it decodes to: The resulting comment.png file looks like this: Let’s check its EXIF data: That Dctf entry with value <REDACTED_HASH> looks interesting, but it isn’t the flag. Googling it reveals that it is the MD5 hash of the string brainloller. _Brainloller_ is a visual dialect of the _brainfuck_ programming langu

```bash
exiftool comment.png
ExifTool Version Number         : 9.72
File Name                       : comment.png
Directory                       : .
File Size                       : 760 bytes
File Modification Date/Time     : 2014:10:19 17:00:51+02:00
File Access Date/Time           : 2014:10:19 16:58:04+02:00
File Inode Change Date/Time     : 2014:10:19 17:00:51+02:00
File Permissions                : rw-r--r--
File Type                       : PNG
MIME Type                       : image/png
Image Width                     : 28
Image Height                    : 20
Bit Depth                       : 8
Color Type                      : RGB
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
Pixels Per Unit X               : 3780
Pixels Per Unit Y               : 3780
Pixel Units                     : meters
Modify Date                     : 2014:10:13 22:32:08
XMP Toolkit                     : Image::ExifTool 9.46
Dctf                            : 6fb53295b535ebdffa1ac8843fc6acdd
Image Size                      : 28x20
```

**Expected:** reveals that it is the MD5 hash of the string brainloller.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/misc-300/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/misc-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
