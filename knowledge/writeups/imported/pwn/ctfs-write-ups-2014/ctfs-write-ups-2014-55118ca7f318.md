# Ghost in the Shellcode 2014: lugkist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E7350C98B327BB3`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2014/lugkist/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/lugkist/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Ghost In The Shellcode 2014
**Difficulty:** 

## Description

The headers of the provided lugkist-3c99ed66685a73f333dde7cddfe5e9a4fd3651f0 file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc lugkist.txt unxz lugkist.txt Alternatively, extract the provided file using p7zip: Then, … (TODO) The flag is Power overwhelming? Back in my day cheats did not have spaces..

## Concept

The headers of the provided lugkist-3c99ed66685a73f333dde7cddfe5e9a4fd3651f0 file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc lugkist.txt unxz lugkist.txt Alternatively, extract the provided file using p7zip: Then, … (TODO) The flag is Power overwhelming? Back in my day cheats did not have spaces..

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2014: lugkist and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

The headers of the provided lugkist-3c99ed66685a73f333dde7cddfe5e9a4fd3651f0 file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc lugkist.txt unxz lugkist.txt Alternatively, extract the provided file using p7zip: Then, … (TODO) The flag is Power overwhelming? Back in my day cheats did not have spaces..

```bash
7z x lugkist-3c99ed66685a73f333dde7cddfe5e9a4fd3651f0
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2014/lugkist/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/lugkist/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
