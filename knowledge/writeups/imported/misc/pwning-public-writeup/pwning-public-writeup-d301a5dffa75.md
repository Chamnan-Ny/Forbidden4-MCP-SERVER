# Tooooo - Misc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48C019F86A9B4A28`
> Repository: pwning/public-writeup
> Original path: hitcon2018/tooooo/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/tooooo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

Public hitcon 2018 write-up for Tooooo - Misc.

## Concept

Public hitcon 2018 write-up for Tooooo - Misc.

## Objective

Reproduce the documented solution for Tooooo - Misc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
.text:0000000000110700                 MOV             X4, #0
.text:0000000000110704                 MOV             X3, #0
.text:0000000000110708                 BFXIL           X3, X4, #0, #0x30 ; '0'
.text:000000000011070C                 MOV             W1, #0
.text:0000000000110710                 MOV             X2, #0
.text:0000000000110714                 FMOV            D0, X2
.text:0000000000110718                 BFI             X3, X1, #0x30, #0xF ; '0'
.text:000000000011071C                 MOV             W0, #0
.text:0000000000110720                 BFI             X3, X0, #0x3F, #1 ; '?'
.text:0000000000110724                 FMOV            V0.D[1], X3
.text:0000000000110728                 RET

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
.text:0000000000063E90                 ADRP            X0, #aBinSh@PAGE ; "/bin/sh"
.text:0000000000063E94                 ADD             X0, X0, #aBinSh@PAGEOFF ; "/bin/sh"
.text:0000000000063E98                 BL              execl

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/tooooo/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/tooooo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
