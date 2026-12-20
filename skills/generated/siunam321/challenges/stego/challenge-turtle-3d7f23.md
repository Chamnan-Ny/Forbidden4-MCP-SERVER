---
id: challenge-turtle-3d7f23
name: turtle
description: In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at those frame, I found that the 40th frame has the flag! Flag: <REDACTED_FLAG>
category: stego
triggers: [turtle, lsb_extraction, ritsec ctf 2023]
tools: [file, binwalk, exiftool, steghide, foremost]
artifacts: [.gif]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-e639deae26cb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# turtle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e639deae26cb.json` (`TECH-BDA70DC2AC9BADDC`)
**Source validation:** `imported`

## When to use

- turtle
- lsb_extraction
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at tho

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:30(HKT)]
└> file turtle.gif
turtle.gif: GIF image data, version 89a, 224 x 126
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:44(HKT)] └> exiftool turtle.gif ExifTool Version Number : 12.57 File Name : turtle.gif [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at tho

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:37:45(HKT)]
└> /opt/Stegsolve.jar
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:44(HKT)] └> exiftool turtle.gif ExifTool Version Number : 12.57 File Name : turtle.gif [...]

## Placeholders to review

`RITSEC`, `HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
