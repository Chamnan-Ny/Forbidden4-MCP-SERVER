# Magic Padding Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EF50FBEF7590C45`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Cryptography/Magic Padding Oracle/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/Magic%20Padding%20Oracle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you help us retreive the flag from this crypto service? Connect with nc 2018shell1.picoctf.com 27533. We were able to recover some Source Code.

## Concept

Can you help us retreive the flag from this crypto service? Connect with nc 2018shell1.picoctf.com 27533. We were able to recover some Source Code.

## Objective

Reproduce the documented solution for Magic Padding Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat

## Phases

### exploitation: Solution

We have to submit the encrypted JSON string with the "is_admin" property set to a string called "true" and the "expires" property changed to a date later than the date the string was submitted. Also take note that the date string has to adhere to the following format: %Y-%m-%d. The "username" property has to be present but can be of any value. This JSON string: {"username": "cafebabe!","is_admin": "true","expires": "2020-1-1"} was accepted. The encrypted JSON string is: bab23fa6e34b02b1b4279bf85

**Expected:** output the corresponding decrypted ciphertext block.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Cryptography/Magic Padding Oracle/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/Magic%20Padding%20Oracle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
