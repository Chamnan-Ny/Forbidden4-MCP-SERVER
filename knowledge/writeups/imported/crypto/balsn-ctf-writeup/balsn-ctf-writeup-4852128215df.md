# DEF CON CTF Qualifier 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCAE13E4E3CBD694`
> Repository: balsn/ctf_writeup
> Original path: 20180512-defconctfqual/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180512-defconctfqual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 20180512 Defconctfqual
**Difficulty:** 

## Description

Original binary in range 0x05ad ~ 0x08d3 is filled with X. Search through all 8! permutation of fragments to get the flag.

## Concept

Original binary in range 0x05ad ~ 0x08d3 is filled with X. Search through all 8! permutation of fragments to get the flag.

## Objective

Reproduce the documented solution for DEF CON CTF Qualifier 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- flag is <REDACTED_FLAG>

## Tools

curl, python, pwntools, gdb, ida

## Phases

### flag_recovery: flag is <REDACTED_FLAG>

import sys dim = int(sys.argv[1]) flag = '......................................' reset = False # Change to False when known part is long enough

Documented artifact:
### flagsifier - Reverse
* Part 1
    ##### Behavior
    * Input is composed of 38 28x28 handwritten English characters.
    * Random combination of characters will be predicted as class 3.
    * Repeat a character 38 times will be predicted as class 14~39, which is class A~Z.
    * Using gradient ascent on input image will not produce readable picture. When we add a constraint that all 38 characters should be the same, class 14~39 can generate input with score 1, but failed on class 1~13. Implies that class 1~13 is consists of multiple characters.
    * Start with random combination of characters, we use Simulated Annealing to replace characters in input image. We can generate input image for each class with very high score. The images is not unique, but will be similar to ground truth.
    * Class 0 starts with a lot of `O` that isn't like a flag.
    * Class 1 is `OOOTHISISA.....MESSAGETOWASTEYOURTIME` which is a fake flag.
    * Class 2 starts with `OOO`.
    * Class 3~13 doesn't start with `OOO`.
    * We guessed Class 2 is true flag, so we generate a lot of possible input images to get probabilities of each character at each position.
    * Code:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20180512-defconctfqual/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180512-defconctfqual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
