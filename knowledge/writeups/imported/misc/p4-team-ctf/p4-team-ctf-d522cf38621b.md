# Logarithms are hard (misc, 10p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75850CA0B4F15424`
> Repository: p4-team/ctf
> Original path: 2017-04-21-plaidctf/logarithms/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/logarithms/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 04 21 PlaidCTF
**Difficulty:** 

## Description

PL As in previous editions of Plaid CTF we have a misc task regarding some bug in numerical computation. This time it is calculation is exponent function. Quick googling gets us to: http://www.datamath.org/Story/LogarithmBug.htm which says that some calculators would get the result wrong and instead of 2.7182818 give 2.7191928. We submit the latter as a flag and get 10 points.

## Concept

PL As in previous editions of Plaid CTF we have a misc task regarding some bug in numerical computation. This time it is calculation is exponent function. Quick googling gets us to: http://www.datamath.org/Story/LogarithmBug.htm which says that some calculators would get the result wrong and instead of 2.7182818 give 2.7191928. We submit the latter as a flag and get 10 points.

## Objective

Reproduce the documented solution for Logarithms are hard (misc, 10p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- PL version

## Phases

### analysis: ENG

PL As in previous editions of Plaid CTF we have a misc task regarding some bug in numerical computation. This time it is calculation is exponent function. Quick googling gets us to: http://www.datamath.org/Story/LogarithmBug.htm which says that some calculators would get the result wrong and instead of 2.7182818 give 2.7191928. We submit the latter as a flag and get 10 points.

**Expected:** What is e^(1.000000001)?
Please enter in decimal with 7 places.
(For example, if the answer was 2.71828183... the flag would be 2.7182818 )

### analysis: PL version

Tak jak w poprzednich edycjach Plajd CTF mamy zadanie związane z błędami w obliczeniach numerycznych. W tym przypadku chodzi o eksponente. Szybkie googlowanie pozwala nam trafić na http://www.datamath.org/Story/LogarithmBug.htm gdzie możemy wyczytać, że niektóre kalkulatory zamiast 2.7182818 dawały wynik 2.7191928. Wysyłamy niepoprawną wartość jako flagę i dostajemy 10p.

**Expected:** What is e^(1.000000001)?
Please enter in decimal with 7 places.
(For example, if the answer was 2.71828183... the flag would be 2.7182818 )

## Source

- Repository: `p4-team/ctf`
- Path: `2017-04-21-plaidctf/logarithms/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-04-21-plaidctf/logarithms/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
