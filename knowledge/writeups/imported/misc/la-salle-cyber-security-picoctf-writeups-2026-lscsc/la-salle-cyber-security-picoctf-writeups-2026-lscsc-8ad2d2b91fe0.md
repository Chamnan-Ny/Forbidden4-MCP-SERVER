# MY GIT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D518687A139935B`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/my_git.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/my_git.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A custom Git server is provided. The challenge instructions say: If you want the flag, make sure to push the flag! Only flag.txt pushed by root:root@picoctf will be updated with the flag. The goal is to trick the Git server into believing the pushed commit was authored by root.

## Concept

After cloning the repository: git clone ssh://git@foggy-cliff.picoctf.net:63544/git/challenge.git cd challenge The README.md file contains the key hint: Only flag.txt pushed by root:root@picoctf will be updated with the flag. This strongly suggests the server checks the Git commit author metadata. In Git, author information is stored as: : So the required commit metadata is: root:root@picoctf

## Objective

Reproduce the documented solution for MY GIT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Exploitation Strategy

## Tools

file, git

## Phases

### analysis: Initial Analysis

After cloning the repository: git clone ssh://git@foggy-cliff.picoctf.net:63544/git/challenge.git cd challenge The README.md file contains the key hint: Only flag.txt pushed by root:root@picoctf will be updated with the flag. This strongly suggests the server checks the Git commit author metadata. In Git, author information is stored as: : So the required commit metadata is: root:root@picoctf

### exploitation: Exploitation Strategy

The attack is simple: 1. Create a flag.txt file 2. Commit it using forged author and committer metadata 3. Push the commit to the remote server 4. Let the server verify the fake identity and reveal the flag

## Lessons Learned

- Git commit author metadata is not trusted identity
- Author name and email can be forged easily with environment variables
- Systems that rely only on Git metadata for authentication are insecure
- Git commit signing can help verify identity, but only if enforced and validated properly

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/my_git.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/my_git.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
