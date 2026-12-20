# you can't see me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6E8E1EA410B673F`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/you can't see me/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/you%20can't%20see%20me/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

'...reading transmission... Y.O.U. .C.A.N.'.T. .S.E.E. .M.E. ...transmission ended...' Maybe something lies in /problems/you-can-t-see-me_3_1a39ec6c80b3f3a18610074f68acfe69.

## Concept

'...reading transmission... Y.O.U. .C.A.N.'.T. .S.E.E. .M.E. ...transmission ended...' Maybe something lies in /problems/you-can-t-see-me_3_1a39ec6c80b3f3a18610074f68acfe69.

## Objective

Reproduce the documented solution for you can't see me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Doing ls -la, you can see the file with the period character as its name. As this character has special meaning when it comes to the linux file systems, when you try to _cat_ it normally, you get the error saying that the period character is a directory. Therefore you, can try using the _cat_ command by listing all files using the _*_ special character. Do cat .* to get the flag.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/you can't see me/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/you%20can't%20see%20me/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
