# ASIS Cyber Security Contest Finals 2014: Antenna

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71989C8155716FFA`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/antenna/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/antenna/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc antenna unxz antenna Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: (TODO)

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc antenna unxz antenna Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: (TODO)

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Antenna and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc antenna unxz antenna Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: (TODO)

```bash
file antena_bffb7c0bfe9d5eac2e1364ce7ceb995e
antena_bffb7c0bfe9d5eac2e1364ce7ceb995e: xz compressed data
```

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc antenna unxz antenna Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: (TODO)

```bash
7z x antena_bffb7c0bfe9d5eac2e1364ce7ceb995e
```

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc antenna unxz antenna Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: (TODO)

```bash
file antenna
antenna: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.26, stripped
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/antenna/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/antenna/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
