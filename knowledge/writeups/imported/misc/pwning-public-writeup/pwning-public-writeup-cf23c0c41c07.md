# algo auth - misc - Writeup by Corwin de Boor (@strikeskids)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4B095A68AE166DB`
> Repository: pwning/public-writeup
> Original path: codegate2019/algo_auth/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/algo_auth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Codegate 2019
**Difficulty:** 

## Description

Public codegate 2019 write-up for algo auth - misc - Writeup by Corwin de Boor (@strikeskids).

## Concept

Public codegate 2019 write-up for algo auth - misc - Writeup by Corwin de Boor (@strikeskids).

## Objective

Reproduce the documented solution for algo auth - misc - Writeup by Corwin de Boor (@strikeskids) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ==> Hi, I like an algorithm. So, i make a new authentication system.
==> It has a total of 100 stages.
==> Each stage gives a 7 by 7 matrix below sample.
==> Find the smallest path sum in matrix, 
    by starting in any cell in the left column and finishing in any cell in the right column, 
    and only moving up, down, and right.
==> The answer for the sample matrix is 12.
==> If you clear the entire stage, you will be able to authenticate.

[sample]
99 99 99 99 99 99 99 
99 99 99 99 99 99 99 
99 99 99 99 99 99 99 
99 99 99 99 99 99 99 
99  1  1  1 99  1  1 
 1  1 99  1 99  1 99 
99 99 99  1  1  1 99 

If you want to start, type the G key within 10 seconds....>>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** @@@@@ Congratz! Your answers are an answer

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** RkxBRyA6IGcwMG9vT09kX2owQiEhIV9fX3VuY29tZm9ydDRibGVfX3MzY3VyaXR5X19pc19fbjB0X180X19zZWN1cml0eSEhISEh

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** FLAG : g00ooOOd_j0B!!!___uncomfort4ble__s3curity__is__n0t__4__security!!!!!

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2019/algo_auth/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/algo_auth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
