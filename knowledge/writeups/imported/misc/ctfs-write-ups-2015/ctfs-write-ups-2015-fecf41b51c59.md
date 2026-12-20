# Th3Jackers CTF 2015: TRLOL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87ED010BCC08B697`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/trivia/trivia150/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/trivia/trivia150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym Googling for 58076138 in Google Images results in this meme: The text we read is: Hey your flag is ZmxhZ3t1dTIwMTV1dX0 - I will find you and kill you base64 decoding this string via echo 'ZmxhZ3t1dTIwMTV1dX0' | base64 --decode results in <REDACTED_FLAG>

## Concept

by polym Googling for 58076138 in Google Images results in this meme: The text we read is: Hey your flag is ZmxhZ3t1dTIwMTV1dX0 - I will find you and kill you base64 decoding this string via echo 'ZmxhZ3t1dTIwMTV1dX0' | base64 --decode results in <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: TRLOL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym Googling for 58076138 in Google Images results in this meme: The text we read is: Hey your flag is ZmxhZ3t1dTIwMTV1dX0 - I will find you and kill you base64 decoding this string via echo 'ZmxhZ3t1dTIwMTV1dX0' | base64 --decode results in <REDACTED_FLAG>

```bash
echo 'ZmxhZ3t1dTIwMTV1dX0u' | base64 --decode
<REDACTED_FLAG>.
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/trivia/trivia150/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/trivia/trivia150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
