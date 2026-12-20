# Dumpster Fire (forensics, 957 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A27EA1155BEC1E1`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/forensics_dumpster_fire/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_dumpster_fire/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The provided zip file contains an entire linux file system. Since we are looking for passwords I checked out etc/shadow and ect/passwd. Normally shadow contains hashed passwords but this one has all of the hashes deleted. The description mentions foxes so looked in the firefox folder and grepped passw. It gave me encryptedPassword":"MFIEEPgAAAAAAAAAAAAAAAAAAAEwFAYIKoZIhvcNAwcECEcjS+e6bXjFBCgCQ0p/1wCqPUmdgXdZWlohMXan4C3jD0bQgzsweyVEpAjJa+P9eOU4" which I can't seem to decrypt. Using Firefox Decrypt we get the flag.

## Concept

The provided zip file contains an entire linux file system. Since we are looking for passwords I checked out etc/shadow and ect/passwd. Normally shadow contains hashed passwords but this one has all of the hashes deleted. The description mentions foxes so looked in the firefox folder and grepped passw. It gave me encryptedPassword":"MFIEEPgAAAAAAAAAAAAAAAAAAAEwFAYIKoZIhvcNAwcECEcjS+e6bXjFBCgCQ0p/1wCqPUmdgXdZWlohMXan4C3jD0bQgzsweyVEpAjJa+P9eOU4" which I can't seem to decrypt. Using Firefox Decrypt we get the flag.

## Objective

Reproduce the documented solution for Dumpster Fire (forensics, 957 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The provided zip file contains an entire linux file system. Since we are looking for passwords I checked out etc/shadow and ect/passwd. Normally shadow contains hashed passwords but this one has all of the hashes deleted. The description mentions foxes so looked in the firefox folder and grepped passw. It gave me encryptedPassword":"MFIEEPgAAAAAAAAAAAAAAAAAAAEwFAYIKoZIhvcNAwcECEcjS+e6bXjFBCgCQ0p/1wCqPUmdgXdZWlohMXan4C3jD0bQgzsweyVEpAjJa+P9eOU4" which I can't seem to decrypt. Using Firefox Decryp

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/forensics_dumpster_fire/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_dumpster_fire/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
