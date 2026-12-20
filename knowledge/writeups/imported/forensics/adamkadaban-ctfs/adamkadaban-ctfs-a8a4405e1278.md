# HackUCF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB58701DCE34D2AC`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/HackUCF/forensics/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/HackUCF/forensics/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

When we extract the archive, we see a git repo Running git checkout doesn't seem to get us anywhere If we write git checkout 14a5c7088e7638abb2232c8cac1c7dd4687819f0 and cat the file, we get the flag: <REDACTED_FLAG>

## Concept

When we extract the archive, we see a git repo Running git checkout doesn't seem to get us anywhere If we write git checkout 14a5c7088e7638abb2232c8cac1c7dd4687819f0 and cat the file, we get the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for HackUCF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
commit 14a5c7088e7638abb2232c8cac1c7dd4687819f0 (HEAD)
Merge: 7e29273 7b82ac0
Author: Carlos Staszeski 
Date:   Thu Mar 15 20:31:39 2018 -0400

    WIP on master: 7e29273 vegan!

commit 7b82ac03c49c0b55a4a8b8ffb3c04c5fe565fba6
Author: Carlos Staszeski 
Date:   Thu Mar 15 20:31:39 2018 -0400

    index on master: 7e29273 vegan!

commit 7e2927361b7e4101e07fc5a475bb244622a275e3
Author: Carlos Staszeski 
Date:   Thu Mar 15 20:29:53 2018 -0400

    vegan!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Checking object directories: 100% (256/256), done.
dangling commit 14a5c7088e7638abb2232c8cac1c7dd4687819f0

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/HackUCF/forensics/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/HackUCF/forensics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
