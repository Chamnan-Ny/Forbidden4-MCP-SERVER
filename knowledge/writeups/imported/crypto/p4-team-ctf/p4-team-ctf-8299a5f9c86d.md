# XSS (re, 6 solves, 900p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69544520C9AF04B3`
> Repository: p4-team/ctf
> Original path: 2018-07-13-meepwn-ctf/re_XSS/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_XSS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 07 13 Meepwn CTF
**Difficulty:** 

## Description

Public 2018 07 13 meepwn ctf write-up for XSS (re, 6 solves, 900p).

## Concept

Public 2018 07 13 meepwn ctf write-up for XSS (re, 6 solves, 900p).

## Objective

Reproduce the documented solution for XSS (re, 6 solves, 900p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Basing on the number of arguments, a different code section is decrypted and injected into a new thread. Dexoring the buffer and loading the buffers as additional binaries in IDA works pretty good.

Here's a tree of execution that sums it up pretty well:

Each node creates the next one by writing code hardcoded in the function body to itself using WriteProcessMemory:

The `aesenc` block represents a code section that encrypts the global string with a one round of aes by using the `aesenc` instruction and a hard-coded key:

So:

* The 16-byte key is read from stdin using getchar
* The input is xored with a hard-coded key
* It's encrypted 9 times with a single round of aes with a hard-coded key
* `aesenclast` is the last round of aes
* The outcome buffer is compared with a hard-coded string
* The result is printed

So all we have to do is reverse the operations and we'll get the flag.

We can't just shuffle the aes rounds though, so we have 2 options:

 * Analyze the thread locks order and come up with the original execution order
 * Brute-force it (#yolo)

Obviously, brute-forcing is faster as there a

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** And get the most printable key: `5B4D656550776E5D` \o/

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-13-meepwn-ctf/re_XSS/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_XSS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
