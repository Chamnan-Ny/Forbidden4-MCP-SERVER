# BreakIn CTF 2015: StrangeImage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3613F9FC7FED4C8`
> Repository: ctfs/write-ups-2015
> Original path: break-in-ctf-2015/forensic/strangelmage/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/break-in-ctf-2015/forensic/strangelmage/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Break In CTF 2015
**Difficulty:** 

## Description

by polym We are given a JPG: Using binwalk, we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.rar. We extract it to find several QR codes: However, this - as most other files in the original archive - is a red herring (or rather hint), as can be seen by decoding the QR codes using zbarimg: It is suggested that the flag is hidden inside I am useless, a PNG. We rename the file accordingly: The PNG is yet another QR code: However, applying zbarimg on this QR code does not reveal a flag, but a hint: Using stegsolve, we find morse-code in the alpha plane values: .- .-. -- ----- .-. ... ...-- .---- ... ..-. ..- -. Decoding this morse-code

## Concept

by polym We are given a JPG: Using binwalk, we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.rar. We extract it to find several QR codes: However, this - as most other files in the original archive - is a red herring (or rather hint), as can be seen by decoding the QR codes using zbarimg: It is suggested that the flag is hidden inside I am useless, a PNG. We rename the file accordingly: The PNG is yet another QR code: However, applying zbarimg on this QR code does not reveal a flag, but a hint: Using stegsolve, we find morse-code in the alpha plane values: .- .-. -- ----- .-. ... ...-- .---- ... ..-. ..- -. Decoding this morse-code

## Objective

Reproduce the documented solution for BreakIn CTF 2015: StrangeImage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, binwalk, foremost

## Phases

### analysis: Write-up

by polym We are given a JPG: Using binwalk, we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.rar. We extract it to find several QR codes: However, this - as most other files in the original archive - is a red herring (or rather hint), as can be seen by decoding the QR codes using zbarimg: It is suggested that the flag is hidden inside I am useless, a PNG. We rename the file accordingly: The PNG is yet another QR code: However, applying

```bash
binwalk stego_200.jpeg | grep -v Zlib
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 703 x 1056, 8-bit/color RGBA, non-interlaced
24644         0x6044          LZMA compressed data, properties: 0x5D, dictionary size: 2097152 bytes, missing uncompressed size
353868        0x5664C         RAR archive data
foremost stego_200.jpeg
Processing: stego_200.jpeg
|*|
tree output
output
├── audit.txt
├── png
│   └── 00000000.png
└── rar
    └── 00000691.rar

2 directories, 3 files
unrar x 00000691.rar

UNRAR 5.21 freeware      Copyright (c) 1993-2015 Alexander Roshal

Extracting from 00000691.rar

Extracting  I am useless                                              OK
Extracting  stego_200.jpeg                                            OK
Extracting  do_not_open_me.txt                                        OK
Extracting  Steganography.pdf                                         OK
Extracting  qrcode.rar                                                OK
All OK
file *
00000691.rar:       RAR archive data, v1d, os: Win32
I am useless:       PNG image data, 280 x 280, 8-bit/color RGBA, non-interlaced
Steganography.pdf:  PDF document, version 1.4
do_not_open_me.txt: ASCII English text, with CRLF line terminators
qrcode.rar:         RAR archive data, v1d, os: Win32
stego_200.jpeg:     PNG image data, 703 x 1056, 8-bit/color RGBA, non-interlaced
```

**Expected:** we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.

### analysis: Write-up (command 2)

by polym We are given a JPG: Using binwalk, we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.rar. We extract it to find several QR codes: However, this - as most other files in the original archive - is a red herring (or rather hint), as can be seen by decoding the QR codes using zbarimg: It is suggested that the flag is hidden inside I am useless, a PNG. We rename the file accordingly: The PNG is yet another QR code: However, applying

```bash
unrar x qrcode.rar

UNRAR 5.21 freeware      Copyright (c) 1993-2015 Alexander Roshal

Extracting from qrcode.rar

Creating    qrcode                                                    OK
Extracting  qrcode/QR1.png                                            OK
Extracting  qrcode/QR10.png                                           OK
Extracting  qrcode/QR11.png                                           OK
Extracting  qrcode/QR2.png                                            OK
Extracting  qrcode/QR3.png                                            OK
Extracting  qrcode/QR4.png                                            OK
Extracting  qrcode/QR5.png                                            OK
Extracting  qrcode/QR6.png                                            OK
Extracting  qrcode/QR7.png                                            OK
Extracting  qrcode/QR8.png                                            OK
Extracting  qrcode/QR9.png                                            OK
All OK
```

**Expected:** we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.

### analysis: Write-up (command 3)

by polym We are given a JPG: Using binwalk, we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.rar. We extract it to find several QR codes: However, this - as most other files in the original archive - is a red herring (or rather hint), as can be seen by decoding the QR codes using zbarimg: It is suggested that the flag is hidden inside I am useless, a PNG. We rename the file accordingly: The PNG is yet another QR code: However, applying

```bash
for i in {1..11}; do zbarimg "QR$i.png"; done
QR-Code:THE
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:FLAG
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:YOU
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:NEED
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:FOR
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:THIS
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:CHALLENGE
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:is
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:hidden
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:in
scanned 1 barcode symbols from 1 images in 0 seconds

QR-Code:I am useless file
scanned 1 barcode symbols from 1 images in 0 seconds
```

**Expected:** we see that inside this JPEG someone hid a rar archive: The rar archive contains another rar archive, qrcode.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `break-in-ctf-2015/forensic/strangelmage/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/break-in-ctf-2015/forensic/strangelmage/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
