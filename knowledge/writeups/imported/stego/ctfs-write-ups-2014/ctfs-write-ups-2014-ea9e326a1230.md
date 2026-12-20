# ASIS Cyber Security Contest Finals 2014: What you see?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AAF4B48ABACDF9F`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/what-you-see/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/what-you-see/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc milad unxz milad Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The PNG file did not contain any apparent stego elements. Googling for the photography studio which made the image (Behrouz Jafarnezhad Photography) quickly lead us to the page with the original image. Unfortunately, the image displayed there had different dimensions (1024×682 vs. 1200×800). If you could somehow find the original image, we could diff it with the provided challenge image. The URL of the image we found was: We tried replacing the dimensions in the URL t

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc milad unxz milad Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The PNG file did not contain any apparent stego elements. Googling for the photography studio which made the image (Behrouz Jafarnezhad Photography) quickly lead us to the page with the original image. Unfortunately, the image displayed there had different dimensions (1024×682 vs. 1200×800). If you could somehow find the original image, we could diff it with the provided challenge image. The URL of the image we found was: We tried replacing the dimensions in the URL t

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: What you see? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc milad unxz milad Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The PNG file did not contain any apparent stego elements. Googling for the photography studio which made the image (Behrouz Jafarnezhad Photography) quickly lead us to the page with the original image. Unfortunately, the image displayed there had different dimensions (102

```bash
file milad_eb1ac478beffbbd33c564fbe6396042f
milad_eb1ac478beffbbd33c564fbe6396042f: xz compressed data
```

**Expected:** http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1024x682.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1200x800.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422.jpg

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc milad unxz milad Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The PNG file did not contain any apparent stego elements. Googling for the photography studio which made the image (Behrouz Jafarnezhad Photography) quickly lead us to the page with the original image. Unfortunately, the image displayed there had different dimensions (102

```bash
7z x milad_eb1ac478beffbbd33c564fbe6396042f
```

**Expected:** http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1024x682.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1200x800.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422.jpg

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc milad unxz milad Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The PNG file did not contain any apparent stego elements. Googling for the photography studio which made the image (Behrouz Jafarnezhad Photography) quickly lead us to the page with the original image. Unfortunately, the image displayed there had different dimensions (102

```bash
file milad
milad: PNG image data, 1200 x 800, 8-bit/color RGB, non-interlaced
```

**Expected:** http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1024x682.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422-1200x800.jpg
...
http://behrouzjafarnezhadphotography.com/wp-content/uploads/2012/02/IMG_3422.jpg

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/what-you-see/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/what-you-see/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
