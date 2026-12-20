# Undo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDB39AC1EAADBFF3`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/undo.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/undo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you reverse a series of Linux text transformations to recover the original flag? A remote service applies several transformations to the flag. At each step, you must enter the Linux command that reverses the last transformation.

## Concept

Connect to the challenge server: The server presents a transformed version of the flag and a hint describing the operation that was applied. To recover the original flag, each transformation must be reversed step-by-step.

## Objective

Reproduce the documented solution for Undo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Step 1 — Base64 Encoding
- Step 2 — Reversed Text
- Step 3 — Underscores Replaced with Dashes

## Tools

netcat

## Phases

### analysis: Initial Analysis

Connect to the challenge server: The server presents a transformed version of the flag and a hint describing the operation that was applied. To recover the original flag, each transformation must be reversed step-by-step.

```bash
nc foggy-cliff.picoctf.net 51710
```

### analysis: Step 1 — Base64 Encoding

Output: Hint: Reverse the encoding:

**Expected:** KW9zOHIwMG5uLWZhMDFnQHplMHNmYTRlRy1nazNnLXRhMWZlcmlyRShTR1BicHZj
...
Base64 encoded the string
...
base64 -d

### analysis: Step 2 — Reversed Text

Output: Hint: Undo the reversal:

**Expected:** )os8r00nn-fa01g@ze0sfa4eG-gk3g-ta1ferirE(SGPbpvc
...
Reversed the text
...
rev

### analysis: Step 3 — Underscores Replaced with Dashes

Output: Hint: Convert dashes back to underscores:

**Expected:** cvpbPGS(Eriref1at-g3kg-Ge4afs0ez@g10af-nn00r8so)
...
Replaced underscores with dashes
...
tr '-' '_'

### analysis: Step 4 — Curly Braces Replaced with Parentheses

Output: Hint: Restore the braces:

Documented artifact:
tr '()' '{}'

**Expected:** cvpbPGS(Eriref1at_g3kg_Ge4afs0ez@g10af_nn00r8so)
...
Replaced curly braces with parentheses

### analysis: Step 5 — ROT13

Output: The string cvpbPGS is a common hint because it is ROT13 for picoCTF. ROT13 is symmetric, meaning applying it again reverses it. Undo ROT13:

Documented artifact:
<REDACTED_FLAG>

**Expected:** tr 'A-Za-z' 'N-ZA-Mn-za-m'

## Lessons Learned

- Many Linux text utilities are reversible
- Transformations must be undone in reverse order
- Useful tools for text manipulation include:
- base64
- rev
- tr
- Recognizing common encodings like ROT13 can speed up CTF solving

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/undo.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/undo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
