# Radix's Terminal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D67CD692E15C00C`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Reversing/Radix's Terminal/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/Radix's%20Terminal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you find the password to Radix's login? You can also find the executable in /problems/radix-s-terminal_0_b6b476e9952f39511155a2e64fb75248?

## Concept

Can you find the password to Radix's login? You can also find the executable in /problems/radix-s-terminal_0_b6b476e9952f39511155a2e64fb75248?

## Objective

Reproduce the documented solution for Radix's Terminal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Based off the hint, we can assume the flag is being encoded in base64 just by doing _strings_

Documented artifact:
cGljb0NURntiQXNFXzY0X2VOQ29EaU5nX2lTX0VBc1lfNDE3OTk0NTF9
Please provide a password!
Congrats, now where's my flag?
Incorrect Password!
;*2$"
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
GCC: (Ubuntu 5.4.0-6ubuntu1~16.04.10) 5.4.0 20160609

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Reversing/Radix's Terminal/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/Radix's%20Terminal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
