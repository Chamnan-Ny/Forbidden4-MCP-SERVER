# Bashcape

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-221AFC5B77E2F18A`
> Repository: sameerfakhoury/CTFWriteups
> Original path: YUCTFv1/Bashcape.md
> Source: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/YUCTFv1/Bashcape.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** YUCTFv 1
**Difficulty:** medium

## Description

Public yuctfv 1 write-up for Bashcape.

## Concept

Reproduce the documented solution for Bashcape and recover the flag.

## Objective

Reproduce the documented solution for Bashcape and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nc xxx.xxx.xxx.xxx 9876

sam: Uh oh... Im FFFFF... cant think straight!
azz: Shiiiiiuuuuuuush... relax, just run the commands here at Brainer.
sam: Wait, really? This is where I reboot and level up?
azz: Exactly! When your brains stuck
sam: time to run and conquer!

/ [BF]$
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
┌──(semopurple㉿SemoPurple)-[~/Desktop/YUCTFv1/YUMISC/Bashcape]
└─$ nc xxx.xxx.xxx.xxx 9876

sam: Uh oh... Im FFFFF... cant think straight!
azz: Shiiiiiuuuuuuush... relax, just run the commands here at Brainer.
sam: Wait, really? This is where I reboot and level up?
azz: Exactly! When your brains stuck
sam: time to run and conquer!

/ [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>++++++++.+++++++.
home
/ [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>-.+.>++++.+++++++.--.--------.
/home [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>-.+.-.>-.+++++.+++++++.
/home/Echo [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>++++++++.+++++++.
README.txt
stuff
/home/Echo [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>-.--.+++++++++++++++++++.++++++++++++.-------------.----.+++.+++++++++.--------.>.++++.----.
Decode the chaos, navigate the loops, and reveal the treasure buried in the code.
/home/Echo [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>-.+.>+++++++++++++++.+.+.---------------..
/home/Echo/stuff [BF]$ ++++++++++[>+>+++>+++++++>++++++++++>>>++++++++.+++++++.
NeuroNexus
MindMatrix
BrainFuel
/home/Echo/stuff [BF

## Source

- Repository: `sameerfakhoury/CTFWriteups`
- Path: `YUCTFv1/Bashcape.md`
- Commit: `c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1`
- URL: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/YUCTFv1/Bashcape.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
