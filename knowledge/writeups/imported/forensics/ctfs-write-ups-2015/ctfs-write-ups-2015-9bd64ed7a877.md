# backdoor CTF 2015: TIM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BD404A4B2F36D3D`
> Repository: ctfs/write-ups-2015
> Original path: backdoor-ctf-2015/forensics/tim/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/forensics/tim/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Backdoor CTF 2015
**Difficulty:** 

## Description

Category: Forensics Points: 100 Author: Abhay Bir Singh Rana Difficulty: Easy Solves: 116 Description: Visit to get the flag.

## Concept

Category: Forensics Points: 100 Author: Abhay Bir Singh Rana Difficulty: Easy Solves: 116 Description: Visit to get the flag.

## Objective

Reproduce the documented solution for backdoor CTF 2015: TIM and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

git

## Phases

### analysis: Write-up

by polym We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag. After joining the commit messages to one, beginning at the oldest commit, we see a hint: We do exactly what the hint tells us to do and receive the flag: Note that there is a padding to confuse people, which is indicated by commits beginning with 00: The flag is not printed here, since this is a long lived CTF.

```bash
echo 4a6f696e2066697273742074776f2063686172616374657273206f66206561636820636f6d6d6974207368613120464c4147 | xxd -r -p
Join first two characters of each commit sha1 FLAG
```

**Expected:** We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag.

### analysis: Write-up (command 2)

by polym We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag. After joining the commit messages to one, beginning at the oldest commit, we see a hint: We do exactly what the hint tells us to do and receive the flag: Note that there is a padding to confuse people, which is indicated by commits beginning with 00: The flag is not printed here, since this is a long lived CTF.

```bash
git rev-list --all | grep -v '^00' | tail -r -n+33 | while read c; do echo -n ${c::2}; done
75[...]
```

**Expected:** We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag.

### analysis: Write-up (command 3)

by polym We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag. After joining the commit messages to one, beginning at the oldest commit, we see a hint: We do exactly what the hint tells us to do and receive the flag: Note that there is a padding to confuse people, which is indicated by commits beginning with 00: The flag is not printed here, since this is a long lived CTF.

```bash
git rev-list --all
d444f3227636477902c4badc8e35a27cadab456c
009d01e1b04bf2bf2d9bebd666e8d167fae1dc1a
006d89cdd1a4ea3620bc6d4f865a2e341f5ee79a
[...]
00d3be57b5291c68585e8eaadc8c159bbfe7d8e9
05928975ce6acd49c30a5314fa4019d73046ec84
676c0278c6602ca337e0666347eed1c62b1e5e27
[...]
75ae4979ffbb663dbc665495cf892e108114adcd
0068a486c186d9e38e51f87720a0dd65c3e8384d
[...]
0075376f5b95ab02608746da37cd7bfa54ccbc89
```

**Expected:** We see in the github repo that there are several commits, each having an ASCII character commit message of length 2 up until the last commit, which just says Adds flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `backdoor-ctf-2015/forensics/tim/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/forensics/tim/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
