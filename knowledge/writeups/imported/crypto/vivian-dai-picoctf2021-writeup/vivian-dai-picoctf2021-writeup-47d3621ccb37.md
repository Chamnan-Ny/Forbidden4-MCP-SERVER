# Dachshund Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4305C8DD8E1CEEDD`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Cryptography/Dachshund Attacks/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/Dachshund%20Attacks/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

What if d is too small? Connect with nc mercury.picoctf.net 36463.

## Concept

What if d is too small? Connect with nc mercury.picoctf.net 36463.

## Objective

Reproduce the documented solution for Dachshund Attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

Connecting to nc mercury.picoctf.net 36463 in the webshell, it gives us the values of e, n and c. Give it like 10 seconds for it to return these values. As you could probably tell, it's encrypted using RSA. Now, the picture in the hint refers to Dachshund dogs. Searching up "dachshund" on Google, it returns a lot of results, but we're mostly looking for different names for dachshund dogs. Thus, searching up "different names for dachshund dogs" it gives some relevant pages one of them being this

**Expected:** gives us the values of e, n and c.

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Cryptography/Dachshund Attacks/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/Dachshund%20Attacks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
