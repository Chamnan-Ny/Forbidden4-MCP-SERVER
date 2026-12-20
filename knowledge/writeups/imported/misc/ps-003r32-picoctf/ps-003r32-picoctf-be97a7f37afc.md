# Commitment Issues

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B84E7E854B88C95F`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2024/General-Skills/Commitment Issues.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2024/General-Skills/Commitment%20Issues.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Description I accidentally wrote the flag down. Good thing I deleted it! You download the challenge files here: challenge.zip In this easy level challenge we have to perform some git commands. Download the challenge.zip file and unzip the file. Move to drop-in directory and you have a txt file which when cat ourt shows 'TOP SECRET'. we will use git commands to solve this challenge. use '$git + TAB' to view all options for git. flag:<REDACTED_FLAG>

## Concept

Description I accidentally wrote the flag down. Good thing I deleted it! You download the challenge files here: challenge.zip In this easy level challenge we have to perform some git commands. Download the challenge.zip file and unzip the file. Move to drop-in directory and you have a txt file which when cat ourt shows 'TOP SECRET'. we will use git commands to solve this challenge. use '$git + TAB' to view all options for git. flag:<REDACTED_FLAG>

## Objective

Reproduce the documented solution for Commitment Issues and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
wget https://artifacts.picoctf.net/c_titan/77/challenge.zip
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
unzip challenge.zip && cd drop-in
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
git + tab (to view options)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
git log
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
git show  (this will reveal the flag)
```

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2024/General-Skills/Commitment Issues.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2024/General-Skills/Commitment%20Issues.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
