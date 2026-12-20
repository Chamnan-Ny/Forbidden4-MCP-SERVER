# ASIS Cyber Security Contest Finals 2014: Mask

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA4D2AA053AD63F0`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/mask/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/mask/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc mask unxz mask Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, it’s just a bunch of seemingly random, binary data. Let’s use the hint to try to make sense of it, and convert the byte stream into a number. First we use hexdump and xxd to view the hexadecimal representation of the file, but nothing really stands out. Let’s represent the file as a decimal number. Since the file is quite big, we write a Python script for this: After running this script, big-ass-int.txt contains the number, which consists of 674,209 digits: The nu

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc mask unxz mask Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, it’s just a bunch of seemingly random, binary data. Let’s use the hint to try to make sense of it, and convert the byte stream into a number. First we use hexdump and xxd to view the hexadecimal representation of the file, but nothing really stands out. Let’s represent the file as a decimal number. Since the file is quite big, we write a Python script for this: After running this script, big-ass-int.txt contains the number, which consists of 674,209 digits: The nu

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Mask and recover the flag.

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

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc mask unxz mask Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, it’s just a bunch of seemingly random, binary data. Let’s use the hint to try to make sense of it, and convert the byte stream into a number. First we use hexdump and xxd to view the hexadecimal representation of the file, but nothing really stands out. Let’s represen

```bash
file mask_e50b38fc9ba38378c444bd93518e886f
mask_e50b38fc9ba38378c444bd93518e886f: xz compressed data
```

**Expected:** $ head -c 40 big-ass-int.txt
1415926535890932384626433832095028841971

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc mask unxz mask Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, it’s just a bunch of seemingly random, binary data. Let’s use the hint to try to make sense of it, and convert the byte stream into a number. First we use hexdump and xxd to view the hexadecimal representation of the file, but nothing really stands out. Let’s represen

```bash
7z x mask_e50b38fc9ba38378c444bd93518e886f
```

**Expected:** $ head -c 40 big-ass-int.txt
1415926535890932384626433832095028841971

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc mask unxz mask Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, it’s just a bunch of seemingly random, binary data. Let’s use the hint to try to make sense of it, and convert the byte stream into a number. First we use hexdump and xxd to view the hexadecimal representation of the file, but nothing really stands out. Let’s represen

```bash
file mask
mask: data
```

**Expected:** $ head -c 40 big-ass-int.txt
1415926535890932384626433832095028841971

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/mask/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/mask/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
