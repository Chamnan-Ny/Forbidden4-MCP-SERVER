# Pragyan CTF 2015: Haunted 1's

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EA44B09EE58358E`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/crypto/haunted_1s/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/haunted_1s/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym We notice that the numbers in the ciphertext are only 0 or in the range 2-9. The number 1 is missing, hence the task name Haunted 1's. So we replace everything that is not 0 with 1 and decode the resulting binary text into an ASCII string: The flag is {NiCe_0bsErvaTion}.

## Concept

by polym We notice that the numbers in the ciphertext are only 0 or in the range 2-9. The number 1 is missing, hence the task name Haunted 1's. So we replace everything that is not 0 with 1 and decode the resulting binary text into an ASCII string: The flag is {NiCe_0bsErvaTion}.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Haunted 1's and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym We notice that the numbers in the ciphertext are only 0 or in the range 2-9. The number 1 is missing, hence the task name Haunted 1's. So we replace everything that is not 0 with 1 and decode the resulting binary text into an ASCII string: The flag is {NiCe_0bsErvaTion}.

```bash
cat crypted.txt | sed 's/[1-9]/1/g' | perl -lpe '$_=pack"B*",$_'
the flag is {NiCe_0bsErvaTion}
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/crypto/haunted_1s/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/haunted_1s/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
