# tunn3l v1s10n

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23BF50FB29A431EE`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Forensics/tunn3l_v1s10n.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Forensics/tunn3l_v1s10n.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

We get a file called tunn3l_v1s10n. My first reflex is to try to find the flag: strings tunn3l_v1s10n | grep pico but no luck. So I try to discover what type of file I have: file tunn3l_v1s10n gives me only data as an answer. Next I try to see if something is hidden in it with binwalk but no luck. Also display the bytes of the file with hexdump -C tunn3l_v1s10n | less but I don't see anything relevant. So I guess the file is probably a correct file but with a malformed header or something. I try to find what kind of file it is by checking if the first bytes correspond to a known magic number. I just go to this list and Ctrl-F the first bytes output by hexdump. Bingo! This is BMP image.

## Concept

Reproduce the documented solution for tunn3l v1s10n and recover the flag.

## Objective

Reproduce the documented solution for tunn3l v1s10n and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, strings, file, binwalk

## Phases

### exploitation: Solution

So I have a BMP image with a broken header. I look on Google and find a specification for BMP: Now want to look at the bytes of my file and to modify them, so I load my file to HexEd.it. So here in my file I have the magic bytes 42 4D then a size of 0x2c268e bytes, and the offset for the pixel array is 0xd0ba. Then goes the DIB header, and here it seems off, as it also indicates a size of 0xd0ba for the header, while it should only be 40 bytes! So let's change it, and replace BA D0 by 28 00, and

```python
(0x2c268e - 54) // (3*1134) = 850
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Forensics/tunn3l_v1s10n.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Forensics/tunn3l_v1s10n.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
