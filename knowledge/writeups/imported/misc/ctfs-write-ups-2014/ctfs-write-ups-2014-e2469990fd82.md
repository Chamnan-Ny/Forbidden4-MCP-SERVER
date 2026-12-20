# Pwnium CTF 2014: Look closer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1564F3FA5C2E791`
> Repository: ctfs/write-ups-2014
> Original path: pwnium-ctf-2014/look-closer/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/look-closer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Pwnium CTF 2014
**Difficulty:** 

## Description

We are given the Misc1.rar file that fails to open as an archive. If we run the file command it is actually identified as JPEG file: Let’s give it a proper file extension: …and open it. If we look close enough, we can read the flag: The flag is:

## Concept

We are given the Misc1.rar file that fails to open as an archive. If we run the file command it is actually identified as JPEG file: Let’s give it a proper file extension: …and open it. If we look close enough, we can read the flag: The flag is:

## Objective

Reproduce the documented solution for Pwnium CTF 2014: Look closer and recover the flag.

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

We are given the Misc1.rar file that fails to open as an archive. If we run the file command it is actually identified as JPEG file: Let’s give it a proper file extension: …and open it. If we look close enough, we can read the flag: The flag is:

```bash
file Misc1.rar
Misc1.rar: JPEG image data, JFIF standard 1.01, comment: "CREATOR: gd-jpeg v1.0 (using IJ"
```

### analysis: Write-up (command 2)

We are given the Misc1.rar file that fails to open as an archive. If we run the file command it is actually identified as JPEG file: Let’s give it a proper file extension: …and open it. If we look close enough, we can read the flag: The flag is:

```bash
mv Misc1.rar Misc1.jpeg
```

### analysis: Write-up (command 3)

We are given the Misc1.rar file that fails to open as an archive. If we run the file command it is actually identified as JPEG file: Let’s give it a proper file extension: …and open it. If we look close enough, we can read the flag: The flag is:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pwnium-ctf-2014/look-closer/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/look-closer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
