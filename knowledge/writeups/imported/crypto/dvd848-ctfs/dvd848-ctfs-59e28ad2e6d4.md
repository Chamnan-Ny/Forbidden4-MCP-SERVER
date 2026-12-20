# Flags

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C0268714AD42A67`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/Flags.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Flags.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

At first glance, this looks like a simple substitution cipher. The flag format fits the template, so we can safely assume that the sequence starts with "picoctf". The theory is strengthened by the fact that the blue-white-red flag repeats itself twice, and matches C's location. This brings us to: Let's assume that the phrase within the curly brackets is meaningful, as most flags are. Since this is a challenge about flags, and the first word starts with an F, we can guess that it is flags (which makes more sense than flag). This brings us to: My best guess for the flag at this stage was <REDACTED_FLAG>, however that didn't work, and neither did <REDACTED_FLAG>. Several other lon

## Concept

At first glance, this looks like a simple substitution cipher. The flag format fits the template, so we can safely assume that the sequence starts with "picoctf". The theory is strengthened by the fact that the blue-white-red flag repeats itself twice, and matches C's location. This brings us to: Let's assume that the phrase within the curly brackets is meaningful, as most flags are. Since this is a challenge about flags, and the first word starts with an F, we can guess that it is flags (which makes more sense than flag). This brings us to: My best guess for the flag at this stage was <REDACTED_FLAG>, however that didn't work, and neither did <REDACTED_FLAG>. Several other lon

## Objective

Reproduce the documented solution for Flags and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

file

## Phases

### exploitation: Solution:

At first glance, this looks like a simple substitution cipher. The flag format fits the template, so we can safely assume that the sequence starts with "picoctf". The theory is strengthened by the fact that the blue-white-red flag repeats itself twice, and matches C's location. This brings us to: Let's assume that the phrase within the curly brackets is meaningful, as most flags are. Since this is a challenge about flags, and the first word starts with an F, we can guess that it is flags (which

Documented artifact:
<REDACTED_FLAG>

### exploitation: Solution: (command 2)

At first glance, this looks like a simple substitution cipher. The flag format fits the template, so we can safely assume that the sequence starts with "picoctf". The theory is strengthened by the fact that the blue-white-red flag repeats itself twice, and matches C's location. This brings us to: Let's assume that the phrase within the curly brackets is meaningful, as most flags are. Since this is a challenge about flags, and the first word starts with an F, we can guess that it is flags (which

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/Flags.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Flags.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
