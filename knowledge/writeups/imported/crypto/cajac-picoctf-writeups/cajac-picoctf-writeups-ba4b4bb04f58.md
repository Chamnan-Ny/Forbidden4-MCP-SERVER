# substitution1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-617C6D263850FC60`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/substitution1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/308

## Concept

Challenge link: https://learn.cylabacademy.org/library/308

## Objective

Reproduce the documented solution for substitution1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/308

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography, Substitution_cipher
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG
 
Description:
A second message has come in the mail, and it seems almost identical to the first one. 
Maybe the same thing will work again.

Download the message here.

Hints:
1. Try a frequency attack
2. Do the punctuation and the individual words help you make any substitutions?

### exploitation: Solution

The message we were given looks like this (with line breaks added) Compared to the previous challenge there is no key this time. Let's use quipqiup to solve this as before. Input the entire message in the Puzzle text field and press Solve (with the default setting). After a short while, you have the flag at the top of the possible solutions. For additional information, please see the references below.

**Expected:** WYHg (gzray hra wimybas yzs hvij) ias i yums rh wrombysa gswbakyu wromsykykrl. Wrlysgyilyg ias 
masgslysn dkyz i gsy rh wzivvsljsg dzkwz ysgy yzska wasiykxkyu, yswzlkwiv (iln jrrjvklj) gckvvg, 
iln marqvso-grvxklj iqkvkyu. Wzivvsljsg bgbivvu wrxsa i lboqsa rh wiysjraksg, iln dzsl grvxsn, 
siwz uksvng i gyaklj (wivvsn i hvij) dzkwz kg gbqokyysn yr il rlvkls gwraklj gsaxkws. WYHg ias 
i jasiy diu yr vsial i dkns iaaiu rh wrombysa gswbakyu gckvvg kl i gihs, vsjiv slxkarlosly, iln 
ias zrgysn iln mviusn qu oilu gswbakyu jarbmg iarbln yzs dravn hra hbl iln maiwykws. 
Hra yzkg marqvso, yzs hvij kg: <REDACTED_FLAG>

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/substitution1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
