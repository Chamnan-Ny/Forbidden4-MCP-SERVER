# file-run2 picoCTF 2022 Solution - picoctf 2022 file run2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E79B8750FB182DC8`
> Repository: url/picoctfsolutions-com-2af63535f8
> Original path: https://picoctfsolutions.com/picoctf-2022-file-run2
> Source: https://picoctfsolutions.com/picoctf-2022-file-run2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Another simple binary: it expects one argument (Hello!). Provide it on the command line to print the flag.

## Concept

Another simple binary: it expects one argument (Hello!). Provide it on the command line to print the flag.

## Objective

Apply the documented picoctf 2022 file run2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Another simple binary: it expects one argument (Hello!). Provide it on the command line to print the flag.
- picoctf 2022 file run2

## Tools

ltrace

## Phases

### analysis: Recognize picoctf 2022 file run2

Another simple binary: it expects one argument (Hello!). Provide it on the command line to print the flag.

### exploitation: picoctf 2022 file run2

Apply the documented picoctf 2022 file run2 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 run

### analysis: picoctf 2022 file run2 (implementation 2)

Apply the documented picoctf 2022 file run2 technique with challenge-specific parameters and inspect the result.

**Expected:** ./run
 'Hello!'

### analysis: picoctf 2022 file run2 (implementation 3)

Apply the documented picoctf 2022 file run2 technique with challenge-specific parameters and inspect the result.

**Expected:** ltrace
 ./run
 wrong-guess

## Source

- Repository: `url/picoctfsolutions-com-2af63535f8`
- Path: `https://picoctfsolutions.com/picoctf-2022-file-run2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-file-run2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
