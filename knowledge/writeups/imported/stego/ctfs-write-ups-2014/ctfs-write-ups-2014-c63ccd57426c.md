# ASIS Cyber Security Contest Quals 2014: Tortureous sound

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BAF452BB0A635EE`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/tortureous-sound/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/tortureous-sound/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego\_75 unxz stego\_75 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, let’s extract the tar archive: …and figure out what the extracted file is: Opening the file in Audacity reveals that it is indeed an audio file with 6 channels. (TODO)

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego\_75 unxz stego\_75 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, let’s extract the tar archive: …and figure out what the extracted file is: Opening the file in Audacity reveals that it is indeed an audio file with 6 channels. (TODO)

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Tortureous sound and recover the flag.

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

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego\_75 unxz stego\_75 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, let’s extract the tar archive: …and figure out what the extracted file is: Opening the file in Audacity reveals that it is indeed an audio file with 6 channels. (TODO)

```bash
file stego_75_5ecb5b98aa04033a9855416daed603c8
stego_75_5ecb5b98aa04033a9855416daed603c8: xz compressed data
```

**Expected:** reveals that it is indeed an audio file with 6 channels.

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego\_75 unxz stego\_75 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, let’s extract the tar archive: …and figure out what the extracted file is: Opening the file in Audacity reveals that it is indeed an audio file with 6 channels. (TODO)

```bash
7z x stego_75_5ecb5b98aa04033a9855416daed603c8
```

**Expected:** reveals that it is indeed an audio file with 6 channels.

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc stego\_75 unxz stego\_75 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Okay, let’s extract the tar archive: …and figure out what the extracted file is: Opening the file in Audacity reveals that it is indeed an audio file with 6 channels. (TODO)

```bash
file stego_75
stego_75: POSIX tar archive (GNU)
```

**Expected:** reveals that it is indeed an audio file with 6 channels.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/tortureous-sound/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/tortureous-sound/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
