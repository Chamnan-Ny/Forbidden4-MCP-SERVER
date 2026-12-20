# Pragyan CTF 2015: Are you a good ripper?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C63A5D85B5BDD12`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/misc/are_you_a_good_ripper/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/misc/are_you_a_good_ripper/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym After extracting the xz archive using unxz here, we are given a POSIX tar archive. We unpack this archive with tar xvf here and get another archive, this time it is a zip archive named misc.zip. If we try to unzip this archive, however, we are asked for a passphrase: We bruteforce the passphrase using a big list of passwords, e.g. rockyou.txt, and fcrackzip: Now we just extract the archive and receive a file flag.txt containing the flag: The flag is 4pesb9b9blkfc08e3z2105b1b6bfif45.

## Concept

by polym After extracting the xz archive using unxz here, we are given a POSIX tar archive. We unpack this archive with tar xvf here and get another archive, this time it is a zip archive named misc.zip. If we try to unzip this archive, however, we are asked for a passphrase: We bruteforce the passphrase using a big list of passwords, e.g. rockyou.txt, and fcrackzip: Now we just extract the archive and receive a file flag.txt containing the flag: The flag is 4pesb9b9blkfc08e3z2105b1b6bfif45.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Are you a good ripper? and recover the flag.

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

by polym After extracting the xz archive using unxz here, we are given a POSIX tar archive. We unpack this archive with tar xvf here and get another archive, this time it is a zip archive named misc.zip. If we try to unzip this archive, however, we are asked for a passphrase: We bruteforce the passphrase using a big list of passwords, e.g. rockyou.txt, and fcrackzip: Now we just extract the archive and receive a file flag.txt containing the flag: The flag is 4pesb9b9blkfc08e3z2105b1b6bfif45.

```bash
unzip misc.zip
Archive:  misc.zip
[misc.zip] flag.txt password:
```

### analysis: Write-up (command 2)

by polym After extracting the xz archive using unxz here, we are given a POSIX tar archive. We unpack this archive with tar xvf here and get another archive, this time it is a zip archive named misc.zip. If we try to unzip this archive, however, we are asked for a passphrase: We bruteforce the passphrase using a big list of passwords, e.g. rockyou.txt, and fcrackzip: Now we just extract the archive and receive a file flag.txt containing the flag: The flag is 4pesb9b9blkfc08e3z2105b1b6bfif45.

```bash
fcrackzip -u -D -p "./rockyou.txt" misc.zip

PASSWORD FOUND!!!!: pw == jumanji
```

### analysis: Write-up (command 3)

by polym After extracting the xz archive using unxz here, we are given a POSIX tar archive. We unpack this archive with tar xvf here and get another archive, this time it is a zip archive named misc.zip. If we try to unzip this archive, however, we are asked for a passphrase: We bruteforce the passphrase using a big list of passwords, e.g. rockyou.txt, and fcrackzip: Now we just extract the archive and receive a file flag.txt containing the flag: The flag is 4pesb9b9blkfc08e3z2105b1b6bfif45.

```bash
cat file.txt
4pesb9b9blkfc08e3z2105b1b6bfif45
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/misc/are_you_a_good_ripper/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/misc/are_you_a_good_ripper/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
