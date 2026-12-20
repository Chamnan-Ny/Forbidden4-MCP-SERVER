# Corruped Disk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E57CE03679443DCB`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Misc/Corrupted disk.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Misc/Corrupted%20disk.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

We've recovered this disk image but it seems to be damaged. Can you recover any useful information from it? A .img disk is given with the challenge.

## Concept

Reproduce the documented solution for Corruped Disk and recover the flag.

## Objective

Reproduce the documented solution for Corruped Disk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, strings, binwalk

## Phases

### exploitation: Solution

First let's perform simple forensics. Let's try to mount the image. It fails (as the decription says, the disk is corrupted). Using strings, we find the string flag.png, as well as other filenames. Sadly, binwalk does not seem to be able to recover relevant files... Then by using hexdump and analysing the output, I retrieve two chunks which look like PNG files (which can be recognized as their magic number, which translate as .PNG in ASCII). We also recognize the IHDR block, also a value to be f

```python
with open('recovered_disk.img', 'rb') as f:
    with open('flag.png', 'wb') as g:
        f.seek(0x16ab0, 0)
        data = f.read(0xfa0 - 0xab0)
        g.write(data)
```

**Expected:** output, I retrieve two chunks which look like PNG files (which can be recognized as their magic number, which translate as .

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Misc/Corrupted disk.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Misc/Corrupted%20disk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
