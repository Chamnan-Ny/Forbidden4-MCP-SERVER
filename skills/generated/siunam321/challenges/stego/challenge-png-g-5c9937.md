---
id: challenge-png-g-5c9937
name: PNG-G
description: 185 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: stego
triggers: [png-g, lsb_extraction, heroctf v 5]
tools: [file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-f620ab4175b9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PNG-G

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f620ab4175b9.json` (`TECH-BA47AA3D9F658FB6`)
**Source validation:** `imported`

## When to use

- PNG-G
- lsb_extraction
- HeroCTF V 5

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a PNG image file. According to HackTricks, we can use a tool called stegoveritas.py, which checks file metadata, create transformed images, brute force LSB, and more.check file metadata, create transformed images, brute force LSB, and more. After the check, we can view it's extracted contents: In result/pngg.png_frame_1.png, we can see the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:24(HKT)]
└> file pngg.png
pngg.png: PNG image data, 500 x 500, 8-bit/color RGB, non-interlaced
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:27(HKT)]
└> eog pngg.png
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)] └> ls -lah results total 12M drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 . drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 .. drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers -rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png -rw-r--r-- 1 siunam nam 51K May 14 14:40 pngg.png_Blue_0.png -rw-r--r-- 1 siunam nam 52K May 14 14:40 pngg.png_Blue_1.png -rw-r--r-- 1 

### 2. Find the flag (command 2)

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

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)] └> ls -lah results total 12M drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 . drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 .. drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers -rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png -rw-r--r-- 1 siunam nam 51K May 14 14:40 pngg.png_Blue_0.png -rw-r--r-- 1 siunam nam 52K May 14 14:40 pngg.png_Blue_1.png -rw-r--r-- 1 

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a PNG image file. According to HackTricks, we can use a tool called stegoveritas.py, which checks file metadata, create transformed images, brute force LSB, and more.check file metadata, create transformed images, brute force LSB, and more. After the check, we can view it's extracted contents: In result/pngg.png_frame_1.png, we can see the flag: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:45:39(HKT)]
└> eog results/pngg.png_frame_1.png
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PNG-G)-[2023.05.14|14:43:44(HKT)] └> ls -lah results total 12M drwxr-xr-x 4 siunam nam 4.0K May 14 14:40 . drwxr-xr-x 3 siunam nam 4.0K May 14 14:40 .. drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 exif drwxr-xr-x 2 siunam nam 4.0K May 14 14:40 keepers -rw-r--r-- 1 siunam nam 527K May 14 14:40 pngg.png_autocontrast.png -rw-r--r-- 1 siunam nam 51K May 14 14:40 pngg.png_Blue_0.png -rw-r--r-- 1 siunam nam 52K May 14 14:40 pngg.png_Blue_1.png -rw-r--r-- 1 

## Placeholders to review

`HKT`, `RGB`, `DOS`, `COM`, `APNG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
