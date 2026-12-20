# Inc0gnito CTF 2015: Reversing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7C0E6BDEDEB41E4`
> Repository: ctfs/write-ups-2015
> Original path: inc0gnito-ctf-2015/reversing/Reversing/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/inc0gnito-ctf-2015/reversing/Reversing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Inc 0 Gnito CTF 2015
**Difficulty:** 

## Description

From the source code given, the KEY may not be hidden somewhere. So, by using strings and grep the output might lead us to the KEY.

## Concept

From the source code given, the KEY may not be hidden somewhere. So, by using strings and grep the output might lead us to the KEY.

## Objective

Reproduce the documented solution for Inc0gnito CTF 2015: Reversing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, strings

## Phases

### analysis: Write-up

From the source code given, the KEY may not be hidden somewhere. So, by using strings and grep the output might lead us to the KEY.

```bash
strings problem.exe | grep KEY
KEY : KACde45f
```

**Expected:** output might lead us to the KEY.

### analysis: Write-up (command 2)

From the source code given, the KEY may not be hidden somewhere. So, by using strings and grep the output might lead us to the KEY.

```bash
python -c "print 'A'*8 + 'Please!'+ '@'  +'A'*77"
AAAAAAAAPlease!@AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
problem.exe AAAAAAAAPlease\!@AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Value of Check : 65
buf2 : Please!@AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
temp = Please!@
KEY : KACde45f
```

**Expected:** output might lead us to the KEY.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `inc0gnito-ctf-2015/reversing/Reversing/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/inc0gnito-ctf-2015/reversing/Reversing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
