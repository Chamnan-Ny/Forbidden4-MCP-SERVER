# Mind your Ps and Qs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-903D3442E7BF8493`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Cryptography/Mind your Ps and Qs/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/Mind%20your%20Ps%20and%20Qs/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

In RSA, a small e value can be problematic, but what about N? Can you decrypt this? values

## Concept

In RSA, a small e value can be problematic, but what about N? Can you decrypt this? values

## Objective

Reproduce the documented solution for Mind your Ps and Qs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

python

## Phases

### analysis: Approach

Here are the contents of values: ....RSA is mean. Just a personal opinion but whatever. First I *ethically* stole some code from here I modifed the code a little bit. Using this website, it took about 20 minutes or so to find the Euler's totient for n which was 1280678415822214057864524798453297819181234364596418349127352680639289550089776560 I ran the slightly modified code which probably would have been better if it wasn't in Java but that's fine. It works. It appears that the flag is reversed

**Expected:** Decrypt my super sick RSA:
c: 62324783949134119159408816513334912534343517300880137691662780895409992760262021
n: 1280678415822214057864524798453297819181910621573945477544758171055968245116423923
e: 65537

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Cryptography/Mind your Ps and Qs/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/Mind%20your%20Ps%20and%20Qs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
