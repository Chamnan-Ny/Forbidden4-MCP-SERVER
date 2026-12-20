# Buenos Aires - Conference

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47B49B39F0CDC031`
> Repository: Dvd848/CTFs
> Original path: 2021_GoogleCTF_BQ/8_Croatia_-_Yacht.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/8_Croatia_-_Yacht.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2021 GoogleCTF BQ
**Difficulty:** 

## Description

You arrive at the location through the coordinates that you got from the assassin, a luxurious yacht. A fat, bald man lies on a puma couch. He sips on a dry martini, smokes the biggest cigar you've ever seen and when he smiles, a golden tooth is revealed. You can’t help but smile back at him, although you think the place seems shady. "Welcome to my yacht, Johnson, finally you show us your face. Have you killed the AGENT now? Good! You’re here to collect your reward I presume? I’ll have my guy finalize the transaction but before you leave I need a small favour from you." It seems that he is mistaking you for the assassin but you don’t mind. Challenge: Hide and seek (misc) The man hands you a pendrive which you reluctantly connect to your laptop. He says he got it from a partner, and the partner claims that he hid valuable information in that PNG there. The problem is, it looks empty. See

## Concept

You arrive at the location through the coordinates that you got from the assassin, a luxurious yacht. A fat, bald man lies on a puma couch. He sips on a dry martini, smokes the biggest cigar you've ever seen and when he smiles, a golden tooth is revealed. You can’t help but smile back at him, although you think the place seems shady. "Welcome to my yacht, Johnson, finally you show us your face. Have you killed the AGENT now? Good! You’re here to collect your reward I presume? I’ll have my guy finalize the transaction but before you leave I need a small favour from you." It seems that he is mistaking you for the assassin but you don’t mind. Challenge: Hide and seek (misc) The man hands you a pendrive which you reluctantly connect to your laptop. He says he got it from a partner, and the partner claims that he hid valuable information in that PNG there. The problem is, it looks empty. See

## Objective

Reproduce the documented solution for Buenos Aires - Conference and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, pngcheck

## Phases

### exploitation: Solution

Let's check the PNG validity with pngcheck: This PNG has an unknown chunk ID: eDIH, read backwards as HIDe. We'll use Kaitai to extract whatever's there. First, we generate a Python script to access PNG files: Then we use it in the following script: Output: Looks like base64:

```bash
┌──(user@kali)-[/media/sf_CTFs/google/8_Croatia_-_Yacht]
└─$ pngcheck download/hideandseek.png
download/hideandseek.png  illegal (unless recently approved) unknown, public chunk eDIH
ERROR: download/hideandseek.png
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/8_Croatia_-_Yacht]
└─$ ksc ~/utils/forensics/kaitai_struct_formats/image/png.ksy -t python

### exploitation: Solution (command 2)

Let's check the PNG validity with pngcheck: This PNG has an unknown chunk ID: eDIH, read backwards as HIDe. We'll use Kaitai to extract whatever's there. First, we generate a Python script to access PNG files: Then we use it in the following script: Output: Looks like base64:

```python
import png

data = bytearray()

p = png.Png.from_file("download/hideandseek.png")
for chunk in p.chunks:
    if chunk.type == "eDIH":
        data += chunk.body

print(data.decode())
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/8_Croatia_-_Yacht]
└─$ ksc ~/utils/forensics/kaitai_struct_formats/image/png.ksy -t python

### exploitation: Solution (command 3)

Let's check the PNG validity with pngcheck: This PNG has an unknown chunk ID: eDIH, read backwards as HIDe. We'll use Kaitai to extract whatever's there. First, we generate a Python script to access PNG files: Then we use it in the following script: Output: Looks like base64:

```bash
┌──(user@kali)-[/media/sf_CTFs/google/8_Croatia_-_Yacht]
└─$ python3 solve.py
Q1RGe0RpZFlvdUtub3dQTkdpc1Byb25vdW5jZWRQSU5HP30=
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/8_Croatia_-_Yacht]
└─$ ksc ~/utils/forensics/kaitai_struct_formats/image/png.ksy -t python

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_GoogleCTF_BQ/8_Croatia_-_Yacht.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/8_Croatia_-_Yacht.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
