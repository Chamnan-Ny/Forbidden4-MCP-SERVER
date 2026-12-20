# siunam's Website

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-493D8A9FC59E340C`
> Repository: url/siunam321-github-io-87b6cb9631
> Original path: https://siunam321.github.io/ctf/HeroCTF-v5/Steganography/PDF-Mess/
> Source: https://siunam321.github.io/ctf/HeroCTF-v5/Steganography/PDF-Mess/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

117 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

117 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for siunam's Website and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

python, file, foremost, dig

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a PDF file. In this PDF file, it has an image file: We can try to extract that via foremost: However, I ran through all JPG steganography tools, and found nothing. Then, I Googled "stegano pdf ctf": This writeup from UIUCTF shows us how to extract embedded file in the PDF: Let's do that! We found a hidden embedded file too! /EmbeddedFile 1: 110 To extract that we can: Oh! We found some JavaScript code! Beautified: As you can see, it's using the cry

**Expected:** ┌[siunam♥earth]-
(
~/ctf/HeroCTF-v5/Steganography/PDF-Mess
)
-[2023.05.14|15:02:37
(
HKT
)]

└> file strange.pdf 
strange.pdf: PDF document, version 1.7, 2 pages
...
┌[siunam♥earth]-
(
~/ctf/HeroCTF-v5/Steganography/PDF-Mess
)
-[2023.05.14|15:03:50
(
HKT
)]

└> foremost 
-i
 strange.pdf
Processing: strange.pdf
|
*
|
┌[siunam♥earth]-
(
~/ctf/HeroCTF-v5/Steganography/PDF-Mess
)
-[2023.05.14|15:03:56
(
HKT
)]

└> 
ls
 
-lah
 output 
total 20K
drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 
.

drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 ..

-rw-r--r--
 1 siunam nam  758 May 14 15:03 audit.txt
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf
...
┌[siunam♥earth]-
(
~/ctf/HeroCTF-v5/Steganography/PDF-Mess
)
-[2023.05.14|15:06:40
(
HKT
)]

└> pdf-parser 
--stats
 strange.pdf                         
This program has not been tested with this version of Python 
(
3.11.2
)

Should you encounter problems, please use Python version 3.11.1
Comment: 4
XREF: 2
Trailer: 2
StartXref: 2
Indirect object: 44
Indirect objects with a stream: 4, 28, 30, 31, 40, 101, 102, 106, 107, 110, 109
  24: 4, 6, 8, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25, 26, 27, 30, 32, 101, 102,

## Source

- Repository: `url/siunam321-github-io-87b6cb9631`
- Path: `https://siunam321.github.io/ctf/HeroCTF-v5/Steganography/PDF-Mess/`
- Commit: ``
- URL: https://siunam321.github.io/ctf/HeroCTF-v5/Steganography/PDF-Mess/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
