# ASIS Cyber Security Contest Finals 2014: TicTac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B70EB62706214743`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/tictac/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/tictac/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc tictac unxz tictac Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: However, tictac seems to be a packet capture file. Running strings on this file reveals a number of hex-encoded strings: The first decoded to pick me: AS, indicating it probably contains the flag: Some hex-strings are duplicates, so we only take the unique ones and decode all of them to form the flag:

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc tictac unxz tictac Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: However, tictac seems to be a packet capture file. Running strings on this file reveals a number of hex-encoded strings: The first decoded to pick me: AS, indicating it probably contains the flag: Some hex-strings are duplicates, so we only take the unique ones and decode all of them to form the flag:

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: TicTac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc tictac unxz tictac Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: However, tictac seems to be a packet capture file. Running strings on this file reveals a number of hex-encoded strings: The first decoded to pick me: AS, indicating it probably contains the flag: Some hex-strings are duplicates, so we only take the unique ones and deco

```bash
file tictac_4c56077190984fde63900b3ba14d11dd
tictac_4c56077190984fde63900b3ba14d11dd: xz compressed data
```

**Expected:** 7069636b206d653a204153
7069636b206d653a204153
7069636b206d653a204953
7069636b206d653a204953
7069636b206d653a205f36
7069636b206d653a206435
7069636b206d653a206435
7069636b206d653a203461
7069636b206d653a203461
7069636b206d653a203637
7069636b206d653a203637
7069636b206d653a203635
7069636b206d653a203635
7069636b206d653a203965
7069636b206d653a203965
7069636b206d653a203435
7069636b206d653a206564
7069636b206d653a206265
7069636b206d653a203633
7069636b206d653a206262
7069636b206d653a206639
7069636b206d653a203039
7069636b206d653a203039
7069636b206d653a206536
7069636b206d653a206231
7069636b206d653a203833
7069636b206d653a203833
7069636b206d653a206120
7069636b206d653a206120
7069636b206d653a20
7069636b206d653a20

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc tictac unxz tictac Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: However, tictac seems to be a packet capture file. Running strings on this file reveals a number of hex-encoded strings: The first decoded to pick me: AS, indicating it probably contains the flag: Some hex-strings are duplicates, so we only take the unique ones and deco

```bash
7z x tictac_4c56077190984fde63900b3ba14d11dd
```

**Expected:** 7069636b206d653a204153
7069636b206d653a204153
7069636b206d653a204953
7069636b206d653a204953
7069636b206d653a205f36
7069636b206d653a206435
7069636b206d653a206435
7069636b206d653a203461
7069636b206d653a203461
7069636b206d653a203637
7069636b206d653a203637
7069636b206d653a203635
7069636b206d653a203635
7069636b206d653a203965
7069636b206d653a203965
7069636b206d653a203435
7069636b206d653a206564
7069636b206d653a206265
7069636b206d653a203633
7069636b206d653a206262
7069636b206d653a206639
7069636b206d653a203039
7069636b206d653a203039
7069636b206d653a206536
7069636b206d653a206231
7069636b206d653a203833
7069636b206d653a203833
7069636b206d653a206120
7069636b206d653a206120
7069636b206d653a20
7069636b206d653a20

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc tictac unxz tictac Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: However, tictac seems to be a packet capture file. Running strings on this file reveals a number of hex-encoded strings: The first decoded to pick me: AS, indicating it probably contains the flag: Some hex-strings are duplicates, so we only take the unique ones and deco

```bash
file tictac
tictac: data
```

**Expected:** 7069636b206d653a204153
7069636b206d653a204153
7069636b206d653a204953
7069636b206d653a204953
7069636b206d653a205f36
7069636b206d653a206435
7069636b206d653a206435
7069636b206d653a203461
7069636b206d653a203461
7069636b206d653a203637
7069636b206d653a203637
7069636b206d653a203635
7069636b206d653a203635
7069636b206d653a203965
7069636b206d653a203965
7069636b206d653a203435
7069636b206d653a206564
7069636b206d653a206265
7069636b206d653a203633
7069636b206d653a206262
7069636b206d653a206639
7069636b206d653a203039
7069636b206d653a203039
7069636b206d653a206536
7069636b206d653a206231
7069636b206d653a203833
7069636b206d653a203833
7069636b206d653a206120
7069636b206d653a206120
7069636b206d653a20
7069636b206d653a20

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/tictac/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/tictac/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
