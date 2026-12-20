# D-CTF 2014: Quest 100 – Warm Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB84517640190276`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/quest-100/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/quest-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

The answer was the MD5 hash of the string password, i.e.: Explanation: 2*4 = 8 = number of bytes in the string password 10*16-8*2 = 128 = number of bits in an MD5 hash 4*8 = 32 = 16*2 = number of bytes in the hexadecimal representation of an MD5 hash

## Concept

The answer was the MD5 hash of the string password, i.e.: Explanation: 2*4 = 8 = number of bytes in the string password 10*16-8*2 = 128 = number of bits in an MD5 hash 4*8 = 32 = 16*2 = number of bytes in the hexadecimal representation of an MD5 hash

## Objective

Reproduce the documented solution for D-CTF 2014: Quest 100 – Warm Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

The answer was the MD5 hash of the string password, i.e.: Explanation: 2*4 = 8 = number of bytes in the string password 10*16-8*2 = 128 = number of bits in an MD5 hash 4*8 = 32 = 16*2 = number of bytes in the hexadecimal representation of an MD5 hash

```bash
md5 -s password
MD5 ("password") = 5f4dcc3b5aa765d61d8327deb882cf99
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/quest-100/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/quest-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
