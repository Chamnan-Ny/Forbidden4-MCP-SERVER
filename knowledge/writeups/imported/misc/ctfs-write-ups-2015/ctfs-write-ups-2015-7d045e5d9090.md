# Th3Jackers CTF 2015: Weird Text

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D19F788ACCE8608`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/misc/misc100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/misc/misc100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym We are given this textfile, consisting of blank newlines, lines containing a specific number of underscores (_) and lines with a lone character. After noticing that four underscore lines preceding the { symbol might match flag, we are convinced that the number of underscores of each line represent a character. Therefore, we can decode the given ciphertext using this command:

## Concept

by polym We are given this textfile, consisting of blank newlines, lines containing a specific number of underscores (_) and lines with a lone character. After noticing that four underscore lines preceding the { symbol might match flag, we are convinced that the number of underscores of each line represent a character. Therefore, we can decode the given ciphertext using this command:

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: Weird Text and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym We are given this textfile, consisting of blank newlines, lines containing a specific number of underscores (_) and lines with a lone character. After noticing that four underscore lines preceding the { symbol might match flag, we are convinced that the number of underscores of each line represent a character. Therefore, we can decode the given ciphertext using this command:

```bash
cat ec5883451bb7d0aa6b5950e39ed5f16d | while read line; do [[ $line =~ '_' ]] && printf \\$(printf "%o" $((${#line}+96))) || echo -n $line; done
thisizjus7ali77lej0k3;)<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/misc/misc100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/misc/misc100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
