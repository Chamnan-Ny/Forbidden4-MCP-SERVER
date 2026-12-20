# ASIS Cyber Security Contest Finals 2014: Capsule

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5BFC537EF2FB5F1`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/capsule/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/capsule/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc capsule unxz capsule Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Running strings capsule reveals that the file contains the text “Counters provided by dumpcap”. Could this be a broken packet capture file? Let’s try running pcapfix on it: Now we can open fixed_capsule in Wireshark. _Statistics_ → _Protocol Hierarchy_ reveals heavy usage of AFP. After looking through the traffic for a while, we note that one particular frame contains a response that consists of ASCII art (frame.number == 9624). Right-click and select _Copy_ → _By

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc capsule unxz capsule Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Running strings capsule reveals that the file contains the text “Counters provided by dumpcap”. Could this be a broken packet capture file? Let’s try running pcapfix on it: Now we can open fixed_capsule in Wireshark. _Statistics_ → _Protocol Hierarchy_ reveals heavy usage of AFP. After looking through the traffic for a while, we note that one particular frame contains a response that consists of ASCII art (frame.number == 9624). Right-click and select _Copy_ → _By

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Capsule and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, wireshark

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc capsule unxz capsule Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Running strings capsule reveals that the file contains the text “Counters provided by dumpcap”. Could this be a broken packet capture file? Let’s try running pcapfix on it: Now we can open fixed_capsule in Wireshark. _Statistics_ → _Protocol Hierarchy_ reveals heavy u

```bash
file capsule_239acad5fcfe4722e624da66c9c02542
capsule_239acad5fcfe4722e624da66c9c02542: xz compressed data
```

**Expected:** $ pcapfix capsule
pcapfix 1.1.0 (c) 2012-2014 Robert Krause

[*] Reading from file: capsule
[*] Writing to file: fixed_capsule
[*] File size: 2875396 bytes.
[+] This is a PCAPNG file.
[-] Minor version number: 256 ==> CORRECTED.
[-] Unknown block type!: 0x01000001 ==> SKIPPING.
[-] Block size mismatch (0x00000001 != 0x00000058) ==> CORRECTED.
[-] Found 76 bytes of unknown data ==> SKIPPING.
[-] Missing IDB for Interface #0 ==> CREATING (#0).
[*] Progress:  20.01 %
[*] Progress:  40.01 %
[*] Progress:  60.00 %
[*] Progress:  80.01 %
[+] SUCCESS: 5 Corruption(s) fixed!

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc capsule unxz capsule Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Running strings capsule reveals that the file contains the text “Counters provided by dumpcap”. Could this be a broken packet capture file? Let’s try running pcapfix on it: Now we can open fixed_capsule in Wireshark. _Statistics_ → _Protocol Hierarchy_ reveals heavy u

```bash
7z x capsule_239acad5fcfe4722e624da66c9c02542
```

**Expected:** $ pcapfix capsule
pcapfix 1.1.0 (c) 2012-2014 Robert Krause

[*] Reading from file: capsule
[*] Writing to file: fixed_capsule
[*] File size: 2875396 bytes.
[+] This is a PCAPNG file.
[-] Minor version number: 256 ==> CORRECTED.
[-] Unknown block type!: 0x01000001 ==> SKIPPING.
[-] Block size mismatch (0x00000001 != 0x00000058) ==> CORRECTED.
[-] Found 76 bytes of unknown data ==> SKIPPING.
[-] Missing IDB for Interface #0 ==> CREATING (#0).
[*] Progress:  20.01 %
[*] Progress:  40.01 %
[*] Progress:  60.00 %
[*] Progress:  80.01 %
[+] SUCCESS: 5 Corruption(s) fixed!

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc capsule unxz capsule Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Running strings capsule reveals that the file contains the text “Counters provided by dumpcap”. Could this be a broken packet capture file? Let’s try running pcapfix on it: Now we can open fixed_capsule in Wireshark. _Statistics_ → _Protocol Hierarchy_ reveals heavy u

```bash
file capsule
capsule: data
```

**Expected:** $ pcapfix capsule
pcapfix 1.1.0 (c) 2012-2014 Robert Krause

[*] Reading from file: capsule
[*] Writing to file: fixed_capsule
[*] File size: 2875396 bytes.
[+] This is a PCAPNG file.
[-] Minor version number: 256 ==> CORRECTED.
[-] Unknown block type!: 0x01000001 ==> SKIPPING.
[-] Block size mismatch (0x00000001 != 0x00000058) ==> CORRECTED.
[-] Found 76 bytes of unknown data ==> SKIPPING.
[-] Missing IDB for Interface #0 ==> CREATING (#0).
[*] Progress:  20.01 %
[*] Progress:  40.01 %
[*] Progress:  60.00 %
[*] Progress:  80.01 %
[+] SUCCESS: 5 Corruption(s) fixed!

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/capsule/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/capsule/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
