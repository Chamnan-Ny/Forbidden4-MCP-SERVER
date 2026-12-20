# Google CTF 2023 - pwn: gradebook writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4D34B6447B8D23F`
> Repository: google/google-ctf
> Original path: 2023/quals/pwn-gradebook/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-gradebook/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Google CTF 2023 - pwn: gradebook writeup.

## Concept

Public 2023 write-up for Google CTF 2023 - pwn: gradebook writeup.

## Objective

Reproduce the documented solution for Google CTF 2023 - pwn: gradebook writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
WELCOME TO THE GOOGLE PUBLIC SCHOOL DISTRICT DATANET

PLEASE LOGON WITH USER PASSWORD:
> pencil

PASSWORD VERIFIED

MENU:
1. OPEN STUDENT FILE
2. UPLOAD STUDENT FILE
3. QUIT

> 2
ENTER FILENAME:
> x
FILE NOT FOUND. GENERATING RANDOM NAME.
GENERATED FILENAME: /tmp/grades_873d2ce28460aa70baea4fd120875041

ENTER FILE SIZE:
> 800

SEND BINARY FILE DATA: [the gradebook file bytes]
MENU:
1. OPEN STUDENT FILE
2. UPLOAD STUDENT FILE
3. QUIT

> 1
ENTER FILENAME:
> /tmp/grades_873d2ce28460aa70baea4fd120875041

  2023, STUDENT NAME: Lightman, David L.

  CLASS #   COURSE TITLE         GRADE    TEACHER    PERIOD    ROOM
—————————————————————————————————————————————————————————————————————
   S-202    BIOLOGY 2              A+     LIGGET       3       214
   E-314    ENGLISH 11B            D      TURMAN       5       172
   H-221    WORLD HISTORY 11B      C      DWYER        2       108
   M-106    TRIG 2                 B      DICKERSON    4       315
   PE-02    PHYSICAL EDUCATION     C      COMSTOCK     1       GYM
   M-122    CALCULUS 1             B      LOGAN        6       240

MENU:
1. ADD GRADE
2. UPDATE GRADE
3. REMOVE GRADE
4. DOWNLOAD GRADEBOOK
5. CLOSE GRADEBOOK
6. QUIT

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
WELCOME TO THE GOOGLE PUBLIC SCHOOL DISTRICT DATANET

PLEASE LOGON WITH USER PASSWORD:
<REDACTED_SECRET>

PASSWORD VERIFIED

MENU:
1. OPEN STUDENT FILE
2. UPLOAD STUDENT FILE
3. QUIT

1337
WELCOME PROFESSOR FALKEN. LET'S PLAY A GAME OF RUSSIAN ROULETTE.

... *click*
... *click*
... *click*
... *click*
... *click*
... *BAM!*
-- CONNECTION TERMINATED --

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/pwn-gradebook/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-gradebook/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
