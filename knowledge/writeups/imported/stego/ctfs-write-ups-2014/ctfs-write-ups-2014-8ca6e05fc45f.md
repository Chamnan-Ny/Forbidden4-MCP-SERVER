# ASIS Cyber Security Contest Quals 2014: Sound Zoo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4664FC7AFF4A7B08`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/sound-zoo/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/sound-zoo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego_150 unxz stego_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: Okay, so it’s an MP3 file that seems to contain a series of engine sounds followed by a computer voice. The computer voice seems to be slowed down though. Open the file in Audacity, go to Effect → Tempo and increase the tempo to 1100% to hear the computer voice reading a code: Since the CTF rules state that each flag is of the format ASIS_x where x is an MD5 hash unless explicitly stated otherwise, the f

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego_150 unxz stego_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: Okay, so it’s an MP3 file that seems to contain a series of engine sounds followed by a computer voice. The computer voice seems to be slowed down though. Open the file in Audacity, go to Effect → Tempo and increase the tempo to 1100% to hear the computer voice reading a code: Since the CTF rules state that each flag is of the format ASIS_x where x is an MD5 hash unless explicitly stated otherwise, the f

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Sound Zoo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, audacity

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego_150 unxz stego_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: Okay, so it’s an MP3 file that seems to contain a series of engine sounds followed by a computer voice. The computer voice seems to be slowed down though. Open the file in Audacity, go to Effect → Tempo and

```bash
file steg_150_e3cdf499ed8341fe750530b93b6ff816
steg_150_e3cdf499ed8341fe750530b93b6ff816: xz compressed data
```

**Expected:** bbe60b482d22ea98a4d0ef205f772a8b

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego_150 unxz stego_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: Okay, so it’s an MP3 file that seems to contain a series of engine sounds followed by a computer voice. The computer voice seems to be slowed down though. Open the file in Audacity, go to Effect → Tempo and

```bash
7z x steg_150_e3cdf499ed8341fe750530b93b6ff816
```

**Expected:** bbe60b482d22ea98a4d0ef205f772a8b

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego_150 unxz stego_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: Okay, so it’s an MP3 file that seems to contain a series of engine sounds followed by a computer voice. The computer voice seems to be slowed down though. Open the file in Audacity, go to Effect → Tempo and

```bash
file stego_150
stego_150: POSIX tar archive
```

**Expected:** bbe60b482d22ea98a4d0ef205f772a8b

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/sound-zoo/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/sound-zoo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
