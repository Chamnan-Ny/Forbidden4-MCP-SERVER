---
id: challenge-pdf-mess-f95ac3
name: PDF-Mess (7e4d90)
description: 117 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: stego
triggers: [pdf-mess, metadata_analysis, heroctf v 5]
tools: [python, file, foremost, dig]
artifacts: [.pdf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-fa5ae1a29797
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PDF-Mess

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-fa5ae1a29797.json` (`TECH-CE483BFEA57F1C44`)
**Source validation:** `imported`

## When to use

- PDF-Mess
- metadata_analysis
- HeroCTF V 5

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a PDF file. In this PDF file, it has an image file: We can try to extract that via foremost: However, I ran through all JPG steganography tools, and found nothing. Then, I Googled "stegano pdf ctf": This writeup from UIUCTF shows us how to extract embedded file in the PDF: Let's do that! We found a hidden embedded file too! /EmbeddedFile 1: 110 To extract that we can: Oh! We found some JavaScript code! Beautified: As you can see, it's using the cry

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:02:37(HKT)]
└> file strange.pdf
strange.pdf: PDF document, version 1.7, 2 pages
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)] └> foremost -i strange.pdf Processing: strange.pdf |*| ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)] └> ls -lah output total 20K drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 . drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 .. -rw-r--r-- 1 siunam nam 758 May 14 15:03 audit.txt drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

### 2. Find the flag (command 2)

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

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)] └> foremost -i strange.pdf Processing: strange.pdf |*| ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)] └> ls -lah output total 20K drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 . drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 .. -rw-r--r-- 1 siunam nam 758 May 14 15:03 audit.txt drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

### 3. Find the flag (command 3)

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

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:50(HKT)] └> foremost -i strange.pdf Processing: strange.pdf |*| ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Steganography/PDF-Mess)-[2023.05.14|15:03:56(HKT)] └> ls -lah output total 20K drwxr-xr-- 4 siunam nam 4.0K May 14 15:03 . drwxr-xr-x 4 siunam nam 4.0K May 14 15:03 .. -rw-r--r-- 1 siunam nam 758 May 14 15:03 audit.txt drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 jpg drwxr-xr-- 2 siunam nam 4.0K May 14 15:03 pdf

## Placeholders to review

`HKT`, `XREF`, `GQI`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
