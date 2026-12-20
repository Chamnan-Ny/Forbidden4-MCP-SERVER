# ASIS Cyber Security Contest Finals 2014: Natural algorithm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-672C20DD8A6F811F`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/natural-algorithm/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/natural-algorithm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sunflower unxz sunflower Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Renaming the file to sunflower.tiff and opening it in an image viewer reveals a picture of a sunflower (who’d have thought?!). A reverse image search shows lots of results regarding Fibonacci numbers in nature. Maybe we should read each byte from the file whose offset corresponds to a Fibonacci number? Let’s see what happens if we do that: Running the above Python script prints: So, we need to figure out what the 10^6th Fibonacci number is, then calculate its

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sunflower unxz sunflower Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Renaming the file to sunflower.tiff and opening it in an image viewer reveals a picture of a sunflower (who’d have thought?!). A reverse image search shows lots of results regarding Fibonacci numbers in nature. Maybe we should read each byte from the file whose offset corresponds to a Fibonacci number? Let’s see what happens if we do that: Running the above Python script prints: So, we need to figure out what the 10^6th Fibonacci number is, then calculate its

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Natural algorithm and recover the flag.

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

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sunflower unxz sunflower Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Renaming the file to sunflower.tiff and opening it in an image viewer reveals a picture of a sunflower (who’d have thought?!). A reverse image search shows lots of results regarding Fibonacci numbers in nature. Maybe we should read each byte from the file whose of

```bash
file sunflower_2b870888a7b24ca81ff00529550ecd5f
sunflower_2b870888a7b24ca81ff00529550ecd5f: xz compressed data
```

**Expected:** I*. ASIS_md5(Fib[10^6])

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sunflower unxz sunflower Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Renaming the file to sunflower.tiff and opening it in an image viewer reveals a picture of a sunflower (who’d have thought?!). A reverse image search shows lots of results regarding Fibonacci numbers in nature. Maybe we should read each byte from the file whose of

```bash
7z x sunflower_2b870888a7b24ca81ff00529550ecd5f
```

**Expected:** I*. ASIS_md5(Fib[10^6])

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc sunflower unxz sunflower Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Renaming the file to sunflower.tiff and opening it in an image viewer reveals a picture of a sunflower (who’d have thought?!). A reverse image search shows lots of results regarding Fibonacci numbers in nature. Maybe we should read each byte from the file whose of

```bash
file sunflower
sunflower: TIFF image data, little-endian
```

**Expected:** I*. ASIS_md5(Fib[10^6])

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/natural-algorithm/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/natural-algorithm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
