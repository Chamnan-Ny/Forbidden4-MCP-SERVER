# EKOVM (vm, 465 points, 22 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEE3C85A2E66BBB8`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/ekovm/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/ekovm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for EKOVM (vm, 465 points, 22 solves).

## Concept

Public 2017 09 17 ekoparty write-up for EKOVM (vm, 465 points, 22 solves).

## Objective

Reproduce the documented solution for EKOVM (vm, 465 points, 22 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** If we now "freeze" the time and execute the program with a constant seed, another thing becomes obvious:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
The encryption happens only one byte at a time, which means that we can easily bruteforce the flag byte by byte.

Let's start off by brute-forcing the seed, as we can see in the screenshot the time is probably equal to a few seconds after 1504329641.

We're going to use a cool LD_PRELOAD trick to set the returned time to whatever we want. Ideally this would be done by returning a environmental value instead of compiling the library each time, but this works too:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** `Correct seed: 1504329734`

Using that value we can write a simple script to solve the rest of the challenge:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
And get the flag without reversing the vm at all: `<REDACTED_FLAG>`

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/ekovm/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/ekovm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
