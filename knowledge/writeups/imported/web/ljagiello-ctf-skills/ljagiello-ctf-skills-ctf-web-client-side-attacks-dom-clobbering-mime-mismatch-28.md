# CTF Web - Client-Side Attacks - DOM Clobbering + MIME Mismatch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8022D620DFDF26F1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#dom-clobbering-mime-mismatch
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

MIME type confusion (Pragyan 2026): CDN/server checks for .jpeg but not .jpg → serves .jpg as text/html → HTML in JPEG polyglot executes as page.

## Concept

Apply the documented DOM Clobbering + MIME Mismatch technique when a challenge shows the same pattern.

## Objective

Apply the documented DOM Clobbering + MIME Mismatch technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- MIME type confusion (Pragyan 2026): CDN/server checks for .jpeg but not .jpg → serves .jpg as text/html → HTML in JPEG polyglot executes as page.
- DOM Clobbering + MIME Mismatch

## Phases

### analysis: Recognize DOM Clobbering + MIME Mismatch

MIME type confusion (Pragyan 2026): CDN/server checks for .jpeg but not .jpg → serves .jpg as text/html → HTML in JPEG polyglot executes as page.

### exploitation: DOM Clobbering + MIME Mismatch

Apply the documented dom clobbering + mime mismatch technique with challenge-specific parameters and inspect the result.

Documented artifact:

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#dom-clobbering-mime-mismatch

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
