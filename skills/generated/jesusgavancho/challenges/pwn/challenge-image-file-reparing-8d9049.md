---
id: challenge-image-file-reparing-8d9049
name: image file reparing
description: We can edit the image Hex header to repair the corrupted image to the correct format. To do that, check the hex header at first.
category: pwn
triggers: [image file reparing, general, unknown, image, file, reparing]
tools: [file, pngcheck]
artifacts: [.jpg, .png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-332f2c6b61cc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# image file reparing

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-332f2c6b61cc.json` (`TECH-06A063EEF984BF18`)
**Source validation:** `imported`

## When to use

- image file reparing
- general
- Unknown

## Steps

### 1. Dump Hex from an Image

We can edit the image Hex header to repair the corrupted image to the correct format. To do that, check the hex header at first.

```bash
xxd example.jpg | head
xxd example.png | head
```

### 2. JPG (FF D8 ...)

To repair a JPG image , run the following command. '\xff\xd8\xff\xe0\x00\x10\x4a\x46\x49\x46\x00\x01' means ‘. . . . . . JFIF . .’. It identifies JPG format. Confirm the header repaired.

```bash
# of=example.jpg: Write to file
# bs=N: Read and write up to N bytes at a time.
# conv=notrunc: Convert the file as per the comma separated symbol list. 'notrunc' means "Do not truncate the output file."
printf '\xff\xd8\xff\xe0\x00\x10\x4a\x46\x49\x46\x00\x01' | dd of=example.jpg bs=1 conv=notrunc
```

### 3. JPG (FF D8 ...) (command 2)

To repair a JPG image , run the following command. '\xff\xd8\xff\xe0\x00\x10\x4a\x46\x49\x46\x00\x01' means ‘. . . . . . JFIF . .’. It identifies JPG format. Confirm the header repaired.

```bash
xxd example.jpg | head

00000000: ffd8 ffe0 0010 4a46 4946 0001 0100 0001  ......JFIF......
00000010: 0001 0000 ffdb 0043 0003 0202 0302 0203  .......C........
00000020: 0303 0304 0303 0405 0805 0504 0405 0a07  ................
...
```

### 4. PNG (89 50 4E 47 ...)

To repair a PNG image, run the following command. '\x89\x50\x4E\x47' means ‘. PNG’. It identifies PNG format. Confirm the header.

```bash
printf '\x89\x50\x4e\x47' | dd of=example.png bs=4 conv=notrunc
```

### 5. PNG (89 50 4E 47 ...) (command 2)

To repair a PNG image, run the following command. '\x89\x50\x4E\x47' means ‘. PNG’. It identifies PNG format. Confirm the header.

```bash
xxd example.png | head

00000000: 8950 4e47 0d0a 1a0a 0000 000d 4948 4452  .PNG........IHDR
00000010: 0000 0320 0000 0320 0806 0000 00db 7006  ... ... ......p.
00000020: 6800 0000 0173 5247 4200 aece 1ce9 0000  h....sRGB.......
...
```

## Placeholders to review

`JFIF`, `IHDR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
