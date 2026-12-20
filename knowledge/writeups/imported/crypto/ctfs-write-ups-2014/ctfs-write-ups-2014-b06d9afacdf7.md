# ASIS Cyber Security Contest Finals 2014: PTOT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12D3A9FF0ABBFB86`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/ptot/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/ptot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc ptot unxz ptot Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The image contains the ‘Periodic Table of Typefaces’ of which you can find a PDF version online. If we compare the original image with the image of the challenge we can see many differences. The differences are highlighted in the following self-made image: Studying this image while keeping the hint in mind we notice that the first element became the third, hence 1 --> 3. Let’s try to do this mapping for all the changes. We propably only need to focus on the numbers as t

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc ptot unxz ptot Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The image contains the ‘Periodic Table of Typefaces’ of which you can find a PDF version online. If we compare the original image with the image of the challenge we can see many differences. The differences are highlighted in the following self-made image: Studying this image while keeping the hint in mind we notice that the first element became the third, hence 1 --> 3. Let’s try to do this mapping for all the changes. We propably only need to focus on the numbers as t

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: PTOT and recover the flag.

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

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc ptot unxz ptot Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The image contains the ‘Periodic Table of Typefaces’ of which you can find a PDF version online. If we compare the original image with the image of the challenge we can see many differences. The differences are highlighted in the following self-made image: Studying this ima

```bash
file PTOT_1d23c8694e5cf6727b9ed21285a0d61f
PTOT_1d23c8694e5cf6727b9ed21285a0d61f: xz compressed data
```

**Expected:** 032487808320262606941174435671771483220190861294622618211941523751741739958462509854242915

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc ptot unxz ptot Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The image contains the ‘Periodic Table of Typefaces’ of which you can find a PDF version online. If we compare the original image with the image of the challenge we can see many differences. The differences are highlighted in the following self-made image: Studying this ima

```bash
7z x PTOT_1d23c8694e5cf6727b9ed21285a0d61f
```

**Expected:** 032487808320262606941174435671771483220190861294622618211941523751741739958462509854242915

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc ptot unxz ptot Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The image contains the ‘Periodic Table of Typefaces’ of which you can find a PDF version online. If we compare the original image with the image of the challenge we can see many differences. The differences are highlighted in the following self-made image: Studying this ima

```bash
file ptot
ptot: JPEG image data, JFIF standard 1.01
```

**Expected:** 032487808320262606941174435671771483220190861294622618211941523751741739958462509854242915

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/ptot/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/ptot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
