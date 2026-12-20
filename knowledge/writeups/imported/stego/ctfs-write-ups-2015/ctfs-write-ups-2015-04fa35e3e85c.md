# VolgaCTF Quals CTF 2015: strange text

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56E721FD1083C6D5`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/stego/strange-text/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/strange-text/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by rogdham. We are given a strange text file containing some float numbers. This is (x,y) coordinates data that we have to plot, whereas the x points contain a group key. If we for example split the data on ,, we get this: Here, 0.09.491787910461426 is an x point 0.491787910461426 with key 09 and 0.3002592921257019 is the related y point. We can plot each of these points using matplotlib. This python script does the job and produces the final flag picture: The flag is {!F0rG0tMYUV}.

## Concept

by polym This writeup is based on a writeup by rogdham. We are given a strange text file containing some float numbers. This is (x,y) coordinates data that we have to plot, whereas the x points contain a group key. If we for example split the data on ,, we get this: Here, 0.09.491787910461426 is an x point 0.491787910461426 with key 09 and 0.3002592921257019 is the related y point. We can plot each of these points using matplotlib. This python script does the job and produces the final flag picture: The flag is {!F0rG0tMYUV}.

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: strange text and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by rogdham. We are given a strange text file containing some float numbers. This is (x,y) coordinates data that we have to plot, whereas the x points contain a group key. If we for example split the data on ,, we get this: Here, 0.09.491787910461426 is an x point 0.491787910461426 with key 09 and 0.3002592921257019 is the related y point. We can plot each of these points using matplotlib. This python script does the job and produces the final flag pict

**Expected:** [...]
0.09.491787910461426
0.3002592921257019
0.09.47504711151123
0.30399078130722046
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/stego/strange-text/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/stego/strange-text/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
