# Ghost in the Shellcode 2015 teaser: Lost to Time

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB28489BBAB60902`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2015-teaser/lost-to-time/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2015-teaser/lost-to-time/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ghost In The Shellcode 2015 Teaser
**Difficulty:** 

## Description

The losttotime file has the following contents: (TODO)

## Concept

The losttotime file has the following contents: (TODO)

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2015 teaser: Lost to Time and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file

## Phases

### analysis: Write-up

The losttotime file has the following contents: (TODO)

```bash
file losttotime-fe4ed7af5cefa136e2c72f67810b72b0de269a72cc2f61ce649f6d1ce759b396
losttotime-fe4ed7af5cefa136e2c72f67810b72b0de269a72cc2f61ce649f6d1ce759b396: xz compressed data

unxz  losttotime

file losttotime
losttotime: ASCII text
```

### analysis: Write-up (command 2)

The losttotime file has the following contents: (TODO)

Documented artifact:
IDENT     CTF
          ABS
          SST
          ENTRY     CTF
          SYSCOM    B1
          SPACE  4,10
          ORG    110B
 FWA      BSS    0

 BUFL     EQU    401B

 F        BSS    0
 ZZZZZG0  FILEB  FBUF,BUFL,DTY=2RTT

 CTF      BSS       0
          SB1       1
          SA1       CTFB
          BX6       X1
          SB7       27
          SA6       A1
          SA2       CTFA
          MX0       30
          SA1       A2+B1

 CTF2     BX6       X0*X1
          ZR        X6,CTF4
          JR        FCT
          SA6       A6+B1
          BX6       -X0*X1
          ZR        X6,CTF4
          JR        FCT
          SA6       A6+B1
          SA1       A1+B1
          NZ        X1,CTF2

 CTF4     WRITES    F,CTFB,CTFBL
          ENDRUN

 FCT      SUBR
          CX6       X6
          SB6       X6
          LT        B6,B7,FCT2
          SB6       B6-B7
          SB6       B6+B6
          SB5       B6+B6
          SB5       B5+B5
          SB6       B5+B6
          AX6       X2,B6
          MX7       -10
          BX6       -X7*X6
 FCT2     JP        FCTX

 CTFA     BSS       0
          VFD       6/00B,9/000B,9/000B,9/520B,9/244B,9/120B,9/057B
          VFD       6/40B

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2015-teaser/lost-to-time/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2015-teaser/lost-to-time/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
