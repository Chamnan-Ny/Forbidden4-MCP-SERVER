# PNG-G

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA47AA3D9F658FB6`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Steganography/PNG-G/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Steganography/PNG-G/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

185 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

185 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for PNG-G and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a PNG image file. According to HackTricks, we can use a tool called stegoveritas.py, which checks file metadata, create transformed images, brute force LSB, and more.check file metadata, create transformed images, brute force LSB, and more. After the check, we can view it's extracted contents: In result/pngg.png_frame_1.png, we can see the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:24(HKT)]
└> file pngg.png
pngg.png: PNG image data, 500 x 500, 8-bit/color RGB, non-interlaced
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:27(HKT)]
└> eog pngg.png
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)]
└> ls -lah results 
total 12M
drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 .
drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 ..
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers
-rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_0.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_1.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_2.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_3.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_4.png
-rw-r--r-- 1 siunam nam  45K May 14 14:40 pngg.png_Blue_5.png
-rw-r--r-- 1 siunam nam  31K May 14 14:40 pngg.png_Blue_6.png
-rw-r--r-- 1 siunam nam  13K May 14 14:40 pngg.png_Blue_7.png
-rw-r--r-- 1 siunam nam 248K May 14 14:40 pngg.png_blue_plane.png
-rw-r--r-- 1 siunam nam 599K May 14 14:40 pngg.png_Edge-enhance_More.png

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a PNG image file. According to HackTricks, we can use a tool called stegoveritas.py, which checks file metadata, create transformed images, brute force LSB, and more.check file metadata, create transformed images, brute force LSB, and more. After the check, we can view it's extracted contents: In result/pngg.png_frame_1.png, we can see the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:40:20(HKT)]
└> stegoveritas pngg.png
Running Module: SVImage
+---------------------------+------+
|        Image Format       | Mode |
+---------------------------+------+
| Portable network graphics | RGB  |
+---------------------------+------+
Found something worth keeping!
DOS executable (COM), maybe with interrupt 22h, start instruction 0xeb33eb11 77c93fed
Found something worth keeping!
DOS executable (COM), start instruction 0xeb678fb5 c13af9f8
Found something worth keeping!
DOS executable (COM), start instruction 0xeb2cf23e 8ae61385
Found something worth keeping!
DOS executable (COM), start instruction 0xeb2f9e5c fa2d7341
Found something worth keeping!
DOS executable (COM), start instruction 0xeb2f33cb c3e8bab9
Found something worth keeping!
DOS executable (COM), maybe with interrupt 22h, start instruction 0xeb2f3e79 79cfa2ef
Found something worth keeping!
DOS executable (COM), start instruction 0xeb2f38cf 2f383e8b
Extracting 2 PNG frames.
Running Module: MultiHandler

Exif
====
+---------------------+----------------------------------------------------------+
| key                 | value                                                    |
+---------------------+----------------------------------------------------------+
| SourceFile          | /home/siunam/ctf/HeroCTF-v5/Steganography/PNG-G/pngg.png |
| ExifToolVersion     | 12.57                                                    |
| FileName            | pngg.png                                                 |
| Directory           | /home/siunam/ctf/HeroCTF-v5/Steganography/PNG-G          |
| FileSize            | 512 kB                                                   |
| FileModifyDate      | 2023:05:13 16:24:16+08:00                                |
| FileAccessDate      | 2023:05:13 16:24:36+08:00                                |
| FileInodeChangeDate | 2023:05:13 16:24:35+08:00                                |
| FilePermissions     | -rw-r--r--                                               |
| FileType            | APNG                                                     |
| FileTypeExtension   | png                                                      |
| MIMEType            | image/apng                                               |
| ImageWidth          | 500                                                      |
| ImageHeight         | 500                                                      |
| BitDepth            | 8                                                        |
| ColorType           | RGB                                                      |
| Compression         | Deflate/Inflate                                          |
| Filter              | Adaptive                                                 |
| Interlace           | Noninterlaced                                            |
| AnimationFrames     | 2                                                        |
| AnimationPlays
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)]
└> ls -lah results 
total 12M
drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 .
drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 ..
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers
-rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_0.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_1.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_2.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_3.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_4.png
-rw-r--r-- 1 siunam nam  45K May 14 14:40 pngg.png_Blue_5.png
-rw-r--r-- 1 siunam nam  31K May 14 14:40 pngg.png_Blue_6.png
-rw-r--r-- 1 siunam nam  13K May 14 14:40 pngg.png_Blue_7.png
-rw-r--r-- 1 siunam nam 248K May 14 14:40 pngg.png_blue_plane.png
-rw-r--r-- 1 siunam nam 599K May 14 14:40 pngg.png_Edge-enhance_More.png

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a PNG image file. According to HackTricks, we can use a tool called stegoveritas.py, which checks file metadata, create transformed images, brute force LSB, and more.check file metadata, create transformed images, brute force LSB, and more. After the check, we can view it's extracted contents: In result/pngg.png_frame_1.png, we can see the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:45:39(HKT)]
└> eog results/pngg.png_frame_1.png
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)]
└> ls -lah results 
total 12M
drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 .
drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 ..
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif
drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers
-rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_0.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_1.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_2.png
-rw-r--r-- 1 siunam nam  52K May 14 14:40 pngg.png_Blue_3.png
-rw-r--r-- 1 siunam nam  51K May 14 14:40 pngg.png_Blue_4.png
-rw-r--r-- 1 siunam nam  45K May 14 14:40 pngg.png_Blue_5.png
-rw-r--r-- 1 siunam nam  31K May 14 14:40 pngg.png_Blue_6.png
-rw-r--r-- 1 siunam nam  13K May 14 14:40 pngg.png_Blue_7.png
-rw-r--r-- 1 siunam nam 248K May 14 14:40 pngg.png_blue_plane.png
-rw-r--r-- 1 siunam nam 599K May 14 14:40 pngg.png_Edge-enhance_More.png

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Steganography/PNG-G/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Steganography/PNG-G/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
