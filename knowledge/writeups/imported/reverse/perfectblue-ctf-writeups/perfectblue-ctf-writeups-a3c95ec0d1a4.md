# Hfs-dos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51EE4DB7625D8143`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/hfs-dos/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/hfs-dos/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for Hfs-dos.

## Concept

Reproduce the documented solution for Hfs-dos and recover the flag.

## Objective

Reproduce the documented solution for Hfs-dos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [HFS SECURE SHELL] loaded at 100f:0100 (0x101f0) and ready for some binary carna
ge!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
seg000:0389 switchTable     dw offset j_caseDefault ; DATA XREF: shellMain:switchOnCommand↑o
seg000:0389                                         ; jump table for switch statement
seg000:038B 65 01           dw offset j_casePong    ; jumptable 0000024E case 1
seg000:038D 68 01           dw offset j_caseVersion ; jumptable 0000024E case 2
seg000:038F 6B 01           dw offset j_caseMyid    ; jumptable 0000024E case 3
seg000:0391 6E 01           dw offset j_casePing    ; jumptable 0000024E case 4
seg000:0393 71 01           dw offset j_caseExit    ; jumptable 0000024E case 5
seg000:0395 flag_filename   db 'FLAG1',0,'$'        ; DATA XREF: openFlag+A↑o
seg000:039C inputtedCommand dw 0

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [HFS-DOS]> command not found
[HFS-DOS]> command not found
[HFS-DOS]> exit
[HFS SECURE SHELL] Here is your flag for HFS-MBR: <REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/hfs-dos/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/hfs-dos/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
