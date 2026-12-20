# PicoCTF 2019 Writeup: Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D59D4D541A3D2770`
> Repository: url/tcode2k16-github-io-4d114e6775
> Original path: https://tcode2k16.github.io/blog/posts/picoctf-2019-writeup/forensics/
> Source: https://tcode2k16.github.io/blog/posts/picoctf-2019-writeup/forensics/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This garden contains more than it seems. You can also find the file in /problems/glory-of-the-garden_5_eeb712a9a3bc1998ffcd626af9d63f98 on the shell server. file

## Concept

This garden contains more than it seems. You can also find the file in /problems/glory-of-the-garden_5_eeb712a9a3bc1998ffcd626af9d63f98 on the shell server. file

## Objective

Reproduce the documented solution for PicoCTF 2019 Writeup: Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pwntools, strings, file, exiftool, steghide, zsteg, wireshark, pngcheck

## Phases

### exploitation: Solution

This writeup is by my teammate Theo Lee Opening the file in a hex edior, we see that the file header is very simillar to a PNG signature. We used this website to understand the hex values. A brief overview of PNG datastream structure: (This covers all knowledge needed to complete the problem.) We’ve now mastered PNG chunks. The first 8 bytes of the mystery file can be fixed to the correct PNG signature. Now running command in terminal We see the bytes 43 22 44 52 are in the first chunk’s chunkty

Documented artifact:
5.2 PNG Signature
89 50 4E 47 0D 0A 1A 0A (translated to hex)
This signature indicates that the remainder of the datastream contains a single PNG image, consisting of a series of chunks beginning with an IHDR chunk and ending with an IEND chunk.

5.3 PNG Chunk Layout
Each chunk consists of three or four fields.
LENGTH-CHUNKTYPE-CHUNKDATA-CRC
or
LENGTH(=0)-CHUNKTYPE-CRC
The length field is a four byte integer giving the length of the chunkdata field.
Chunktype is a four byte sequence defining the chunk type.
Chunkdata gives data for the image.
crc is a four byte sequence which uses an algorithm on the preceding bytes to check for corruption in the data.

5.6 Chunk Ordering
Critical chunks
(shall appear in this order, except PLTE is optional)
Chunk name    Multiple allowed        Ordering constraints
IHDR          No                      Shall be first
PLTE          No                      Before first IDAT
IDAT          Yes                     Multiple IDAT chunks

**Expected:** we see that the file header is very simillar to a PNG signature.

### exploitation: Solution (command 2)

This writeup is by my teammate Theo Lee Opening the file in a hex edior, we see that the file header is very simillar to a PNG signature. We used this website to understand the hex values. A brief overview of PNG datastream structure: (This covers all knowledge needed to complete the problem.) We’ve now mastered PNG chunks. The first 8 bytes of the mystery file can be fixed to the correct PNG signature. Now running command in terminal We see the bytes 43 22 44 52 are in the first chunk’s chunkty

```bash
pngcheck mystery
mystery: invalid chunk name "C"DR" (43 22 44 52)
```

**Expected:** we see that the file header is very simillar to a PNG signature.

### exploitation: Solution (command 3)

This writeup is by my teammate Theo Lee Opening the file in a hex edior, we see that the file header is very simillar to a PNG signature. We used this website to understand the hex values. A brief overview of PNG datastream structure: (This covers all knowledge needed to complete the problem.) We’ve now mastered PNG chunks. The first 8 bytes of the mystery file can be fixed to the correct PNG signature. Now running command in terminal We see the bytes 43 22 44 52 are in the first chunk’s chunkty

```bash
pngcheck mystery
mystery CRC error in chunk pHYs (computed 38d82c82, expected 495224f0)
```

**Expected:** we see that the file header is very simillar to a PNG signature.

## Source

- Repository: `url/tcode2k16-github-io-4d114e6775`
- Path: `https://tcode2k16.github.io/blog/posts/picoctf-2019-writeup/forensics/`
- Commit: ``
- URL: https://tcode2k16.github.io/blog/posts/picoctf-2019-writeup/forensics/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
