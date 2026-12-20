# Pragyan CTF 2015: Don't Stop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-163695B88C8DCFA6`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/stegano/dont_stop/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/dont_stop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym We are given a picture: The first thing we do is strings -a Proxy.jpg: There is a md5 hash sum <REDACTED_HASH>, which also is the flag.

## Concept

by polym We are given a picture: The first thing we do is strings -a Proxy.jpg: There is a md5 hash sum <REDACTED_HASH>, which also is the flag.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Don't Stop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings

## Phases

### analysis: Write-up

by polym We are given a picture: The first thing we do is strings -a Proxy.jpg: There is a md5 hash sum <REDACTED_HASH>, which also is the flag.

```bash
strings -a Proxy.jpg
Ducky
Adobe
57RCv9
[...]
1Z5;"A
kjiFF
16bbee7466db38dad50701223d57ace8
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/stegano/dont_stop/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/dont_stop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
