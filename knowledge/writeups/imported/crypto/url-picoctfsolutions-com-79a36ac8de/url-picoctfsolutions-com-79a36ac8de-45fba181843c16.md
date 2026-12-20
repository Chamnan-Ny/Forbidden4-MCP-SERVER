# It is my Birthday 2 picoCTF 2021 Solution - picoctf 2021 it is my birthday 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0061EC23F9689085`
> Repository: url/picoctfsolutions-com-79a36ac8de
> Original path: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday-2
> Source: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Upload two PDFs that are different but share the same SHA-1 hash. The server verifies both files are distinct and have identical SHA-1 digests, then displays the flag.

## Concept

Upload two PDFs that are different but share the same SHA-1 hash. The server verifies both files are distinct and have identical SHA-1 digests, then displays the flag.

## Objective

Apply the documented picoctf 2021 it is my birthday 2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Upload two PDFs that are different but share the same SHA-1 hash. The server verifies both files are distinct and have identical SHA-1 digests, then displays the flag.
- picoctf 2021 it is my birthday 2

## Tools

wget

## Phases

### analysis: Recognize picoctf 2021 it is my birthday 2

Upload two PDFs that are different but share the same SHA-1 hash. The server verifies both files are distinct and have identical SHA-1 digests, then displays the flag.

### exploitation: picoctf 2021 it is my birthday 2

Apply the documented picoctf 2021 it is my birthday 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://shattered.io/static/shattered-1.pdf
```

### analysis: picoctf 2021 it is my birthday 2 (implementation 2)

Apply the documented picoctf 2021 it is my birthday 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://shattered.io/static/shattered-2.pdf
```

### analysis: picoctf 2021 it is my birthday 2 (implementation 3)

Apply the documented picoctf 2021 it is my birthday 2 technique with challenge-specific parameters and inspect the result.

**Expected:** sha1sum
 shattered-1.pdf
 shattered-2.pdf

## Source

- Repository: `url/picoctfsolutions-com-79a36ac8de`
- Path: `https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
