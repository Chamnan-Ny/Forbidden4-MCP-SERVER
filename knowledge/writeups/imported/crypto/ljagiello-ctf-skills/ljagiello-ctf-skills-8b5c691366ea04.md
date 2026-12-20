# Adaptive Difficulty and Model Routing - Submission governor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAE11B9511A928ED`
> Repository: ljagiello/ctf-skills
> Original path: solve-challenge/difficulty-routing.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/solve-challenge/difficulty-routing.md#state-schema
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Before a model change, compress state to about 1,000 tokens, excluding paths and tiny code snippets:

## Concept

Before a model change, compress state to about 1,000 tokens, excluding paths and tiny code snippets:

## Objective

Apply the documented Submission governor technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Keep one small JSON file per active challenge:
- State schema
- Before a model change, compress state to about 1,000 tokens, excluding paths and tiny code snippets:
- Escalation packet
- Represent a candidate as JSON:
- Submission governor

## Tools

python, file

## Phases

### analysis: Recognize Submission governor

Represent a candidate as JSON:

### exploitation: Submission governor

Apply the documented submission governor technique with challenge-specific parameters and inspect the result.

Documented artifact:
{
  "attempts_remaining": 8,
  "reproducible": true,
  "format_valid": true,
  "independent_checks": 1,
  "user_approved": false
}

### analysis: Submission governor (implementation 2)

Apply the documented submission governor technique with challenge-specific parameters and inspect the result.

```bash
python3 solve-challenge/scripts/ctf_router.py --submission candidate.json
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `solve-challenge/difficulty-routing.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/solve-challenge/difficulty-routing.md#state-schema
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/solve-challenge/difficulty-routing.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/solve-challenge/difficulty-routing.md#escalation-packet
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/solve-challenge/difficulty-routing.md#submission-governor

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
