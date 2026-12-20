# Kasiski the Magician

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E2B66832950C690`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Kasiski_the_magician/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Kasiski_the_magician/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Opening the file in a hexeditor: And it contains the flag.txt. It is some kind of zip file. But when trying to decompress it, an error is shown. There is a mistake in one of the offsets? Huh... so time to change the hex.

## Concept

Opening the file in a hexeditor: And it contains the flag.txt. It is some kind of zip file. But when trying to decompress it, an error is shown. There is a mistake in one of the offsets? Huh... so time to change the hex.

## Objective

Reproduce the documented solution for Kasiski the Magician and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Correcting the file

## Tools

file, dcode

## Phases

### analysis: Correcting the file

The correct zip signature is 50 4B 03 04 and that is not correct in our file. So I fixed it: Nice! Now I can extract it! Or not. Well, time to use zip2john and crack the password: <REDACTED_SECRET> Password found. Now on to the flag.txt file:

Documented artifact:
GPKW GEQ N AKQZPC PPCPVILTM CRN M FBXG CYY JVSG MD, LCEM KW ISSE NNEQ <REDACTED_FLAG>

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Kasiski_the_magician/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Kasiski_the_magician/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
