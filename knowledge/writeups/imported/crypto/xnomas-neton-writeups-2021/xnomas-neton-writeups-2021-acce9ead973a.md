# Britisih Scientific

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E4675D877A79442`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Britisih_scientific/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Britisih_scientific/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Since I know that Charles signs his name, I checked the lenghts of the two strings:

## Concept

Since I know that Charles signs his name, I checked the lenghts of the two strings:

## Objective

Reproduce the documented solution for Britisih Scientific and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ciphertext analysis
- Playfair cipher

## Tools

strings, dcode

## Phases

### analysis: Ciphertext analysis

Since I know that Charles signs his name, I checked the lenghts of the two strings:

Documented artifact:
C 	->   Q
h 	->   R
a 	->   R
r 	->   X
l 	->   D
e 	->   R
s 	->   P
  	->   C
W 	->   K
h 	->   E
e 	->   S
a 	->   R
t 	->   S
s 	->   N
t 	->   S
o 	->   W
n 	->   W
e 	->   Y

**Expected:** QRRXDRPCKESRSNSWWY
Charles Wheatstone
...
The Playfair is thus significantly harder to break since the frequency analysis....

### analysis: Playfair cipher

The thing we need to do is generate the table used for ecnryption. And we might be able to do this with his name. First we need to remove duplicates of letters: I omitted J for I as you usually exchange one of the two. And putting it against the ciphertext QRRXDRPCKESRSNSWWY:

Documented artifact:
<REDACTED_FLAG>

**Expected:** Charles Wheatstone

CHARLES WTON
...
PLAYFAIRISTHEBESTX

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Britisih_scientific/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Britisih_scientific/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
