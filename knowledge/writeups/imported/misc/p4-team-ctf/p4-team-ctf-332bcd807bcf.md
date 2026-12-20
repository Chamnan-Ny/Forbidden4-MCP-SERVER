# Angel (RE, 468 points, 20 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-211BA77B88D54C26`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/angel/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/angel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for Angel (RE, 468 points, 20 solves).

## Concept

Public 2017 09 17 ekoparty write-up for Angel (RE, 468 points, 20 solves).

## Objective

Reproduce the documented solution for Angel (RE, 468 points, 20 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
There is some lookup-table stuff going on with `off_804C140` and some dark magic with `some_dark_magic` function ;)

We could reverse the whole program but we're lazy and the encryption has a cool property - the passwords nth check relies only on input bytes we've already analyzed.

This means that we could brute the correct input one byte at a time - we try to append every possible byte to the last successfull input and when we find a match we move one byte forward.

We came up with a nifty little gdb python script:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
We had to brute-force two first letters and then try about 4 different starting inputs but once we got overt that the script ran smoothly.

`you are looking for this <REDACTED_FLAG>`

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/angel/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/angel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
