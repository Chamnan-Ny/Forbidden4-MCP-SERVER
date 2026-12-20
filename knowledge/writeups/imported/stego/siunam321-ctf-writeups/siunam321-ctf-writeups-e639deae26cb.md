# turtle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDA70DC2AC9BADDC`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Steganography/turtle/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Steganography/turtle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at those frame, I found that the 40th frame has the flag! Flag: <REDACTED_FLAG>

## Concept

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at those frame, I found that the 40th frame has the flag! Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for turtle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, binwalk, exiftool, steghide, foremost

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at tho

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:30(HKT)]
└> file turtle.gif
turtle.gif: GIF image data, version 89a, 224 x 126
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:44(HKT)]
└> exiftool turtle.gif
ExifTool Version Number         : 12.57
File Name                       : turtle.gif
[...]

**Fallback:** IF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata.

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a GIF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata. Then, I tried using steghide, binwalk, foremost to extract hidden file inside it, but no dice. Hmm... Since it's a GIF file, let's view it's image *frame by frame*. According to HackTricks, we can use a tool called Stegsolve to view image's frames: Next, go to "Analyse" -> "Frame Browser": We can now view the GIF frame by frame! After looking at tho

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:37:45(HKT)]
└> /opt/Stegsolve.jar
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/turtle)-[2023.04.02|19:35:44(HKT)]
└> exiftool turtle.gif
ExifTool Version Number         : 12.57
File Name                       : turtle.gif
[...]

**Fallback:** IF image file! We can use exiftool to view it's metadata: However, nothing weird in the metadata.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Steganography/turtle/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Steganography/turtle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
