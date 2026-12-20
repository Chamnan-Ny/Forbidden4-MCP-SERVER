# PDF-Mess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE483BFEA57F1C44`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Steganography/PDF-Mess/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Steganography/PDF-Mess/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

117 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

117 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for PDF-Mess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file, foremost, dig

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a PDF file. In this PDF file, it has an image file: We can try to extract that via foremost: However, I ran through all JPG steganography tools, and found nothing. Then, I Googled "stegano pdf ctf": This writeup from UIUCTF shows us how to extract embedded file in the PDF: Let's do that! We found a hidden embedded file too! /EmbeddedFile 1: 110 To extract that we can: Oh! We found some JavaScript code! Beautified: As you can see, it's using the cry

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:02:37(HKT)]
└> file strange.pdf
strange.pdf: PDF document, version 1.7, 2 pages
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)]
└> foremost -i strange.pdf
Processing: strange.pdf
|*|
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)]
└> ls -lah output 
total 20K
drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 .
drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 ..
-rw-r--r-- 1 siunam nam  758 May 14 15:03 audit.txt
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a PDF file. In this PDF file, it has an image file: We can try to extract that via foremost: However, I ran through all JPG steganography tools, and found nothing. Then, I Googled "stegano pdf ctf": This writeup from UIUCTF shows us how to extract embedded file in the PDF: Let's do that! We found a hidden embedded file too! /EmbeddedFile 1: 110 To extract that we can: Oh! We found some JavaScript code! Beautified: As you can see, it's using the cry

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:06:40(HKT)]
└> pdf-parser --stats strange.pdf
This program has not been tested with this version of Python (3.11.2)
Should you encounter problems, please use Python version 3.11.1
Comment: 4
XREF: 2
Trailer: 2
StartXref: 2
Indirect object: 44
Indirect objects with a stream: 4, 28, 30, 31, 40, 101, 102, 106, 107, 110, 109
  24: 4, 6, 8, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25, 26, 27, 30, 32, 101, 102, 103, 104, 105, 106, 108
 /Catalog 1: 1
 /EmbeddedFile 1: 110
 /ExtGState 2: 10, 11
 /Filespec 1: 111
 /Font 4: 5, 7, 12, 17
 /FontDescriptor 3: 9, 13, 18
 /Metadata 1: 107
 /ObjStm 1: 40
 /Page 2: 3, 29
 /Pages 1: 2
 /XObject 2: 28, 31
 /XRef 1: 109
Unreferenced indirect objects: 40 0 R, 109 0 R
Unreferenced indirect objects without /ObjStm objects: 109 0 R
Search keywords:
 /EmbeddedFile 1: 110
 /URI 12: 14, 15, 16, 19, 20, 21, 22, 23, 24, 25, 26, 27
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)]
└> foremost -i strange.pdf
Processing: strange.pdf
|*|
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)]
└> ls -lah output 
total 20K
drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 .
drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 ..
-rw-r--r-- 1 siunam nam  758 May 14 15:03 audit.txt
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a PDF file. In this PDF file, it has an image file: We can try to extract that via foremost: However, I ran through all JPG steganography tools, and found nothing. Then, I Googled "stegano pdf ctf": This writeup from UIUCTF shows us how to extract embedded file in the PDF: Let's do that! We found a hidden embedded file too! /EmbeddedFile 1: 110 To extract that we can: Oh! We found some JavaScript code! Beautified: As you can see, it's using the cry

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:06:46(HKT)]
└> pdf-parser --object 110 --raw --filter strange.pdf > 110_EmbeddedFile
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:07:41(HKT)]
└> cat 110_EmbeddedFile
This program has not been tested with this version of Python (3.11.2)
Should you encounter problems, please use Python version 3.11.1
obj 110 0
 Type: /EmbeddedFile
 Referencing:
 Contains stream

  
      >>
    /Subtype /application/js
  >>

 b"const CryptoJS=require('crypto-js'),key='3d3067e197cf4d0a',ciphertext=CryptoJS['AES']['encrypt'](message,key)['toString'](),cipher='U2FsdGVkX1+2k+cHVHn/CMkXGGDmb0DpmShxtTfwNnMr9dU1I6/GQI/iYWEexsod';"
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)]
└> foremost -i strange.pdf
Processing: strange.pdf
|*|
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)]
└> ls -lah output 
total 20K
drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 .
drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 ..
-rw-r--r-- 1 siunam nam  758 May 14 15:03 audit.txt
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg
drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Steganography/PDF-Mess/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Steganography/PDF-Mess/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
