# Special picoCTF 2023 Solution - picoctf 2023 special

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A26556328A4708A1`
> Repository: url/picoctfsolutions-com-eec208a8e2
> Original path: https://picoctfsolutions.com/picoctf-2023-special
> Source: https://picoctfsolutions.com/picoctf-2023-special
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Special autocorrects every shell command, so you must abuse parameter expansion and braces to execute raw commands and leak the flag.

## Concept

Special autocorrects every shell command, so you must abuse parameter expansion and braces to execute raw commands and leak the flag.

## Objective

Apply the documented picoctf 2023 special technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Special autocorrects every shell command, so you must abuse parameter expansion and braces to execute raw commands and leak the flag.
- picoctf 2023 special

## Phases

### analysis: Recognize picoctf 2023 special

Special autocorrects every shell command, so you must abuse parameter expansion and braces to execute raw commands and leak the flag.

### exploitation: picoctf 2023 special

Apply the documented picoctf 2023 special technique with challenge-specific parameters and inspect the result.

```bash
ssh
 -p
 56058
 ctf-player@saturn.picoctf.net
```

### analysis: picoctf 2023 special (implementation 2)

Apply the documented picoctf 2023 special technique with challenge-specific parameters and inspect the result.

**Expected:** d8819d45

### analysis: picoctf 2023 special (implementation 3)

Apply the documented picoctf 2023 special technique with challenge-specific parameters and inspect the result.

**Expected:** ${parameter=ls blargh}

## Source

- Repository: `url/picoctfsolutions-com-eec208a8e2`
- Path: `https://picoctfsolutions.com/picoctf-2023-special`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-special

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
