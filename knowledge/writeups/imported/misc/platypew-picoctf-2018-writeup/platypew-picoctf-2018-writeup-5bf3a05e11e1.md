# what base is this?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-307AF5A2BC881556`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/what base is this?/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/what%20base%20is%20this?/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

To be successful on your mission, you must be able read data represented in different ways, such as hexadecimal or binary. Can you get the flag from this program to prove you are ready? Connect with nc 2018shell1.picoctf.com 1225.

## Concept

To be successful on your mission, you must be able read data represented in different ways, such as hexadecimal or binary. Can you get the flag from this program to prove you are ready? Connect with nc 2018shell1.picoctf.com 1225.

## Objective

Reproduce the documented solution for what base is this? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

Convert to ASCII for the respective bases. Python or online tools can be used to help convert. 1. Convert from binary 2. Convert from hex 3. Convert from octal Working solution solve.py.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/what base is this?/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/what%20base%20is%20this?/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
