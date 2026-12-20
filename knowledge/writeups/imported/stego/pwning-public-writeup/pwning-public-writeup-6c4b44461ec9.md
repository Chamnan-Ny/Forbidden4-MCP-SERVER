# steg90 imaged

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6265F5199914283`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/steg90-imaged/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg90-imaged/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

imaged is a cute PNG in which the CRC checksums for the image blocks spell out the key

## Concept

imaged is a cute PNG in which the CRC checksums for the image blocks spell out the key

## Objective

Reproduce the documented solution for steg90 imaged and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

So opening this image things look pretty normal. It is a stego problem, but the LSBs don't reveal anything useful. Next on the stego checklist is the palette, which looks fairly normal, but seems very... random. Then we notice that the CRC checksum is all ASCII! The flag turned out to be short enough to read off by hand, but anticipating something long, we wrote a short script to do it nicely, using a 010 PNG template. (This uses the pfp library for parsing 010 templates in Python) This prints o

Documented artifact:
import pfp, struct
print ''.join([struct.pack(">I",c.crc._pfp__value) for c in pfp.parse(data_file="imaged.png", template=open("/home/tyler/Documents/SweetScape/010 Templates/PNGTemplate.bt").read())._pfp__children[1]])

**Expected:** reveal anything useful.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/steg90-imaged/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg90-imaged/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
