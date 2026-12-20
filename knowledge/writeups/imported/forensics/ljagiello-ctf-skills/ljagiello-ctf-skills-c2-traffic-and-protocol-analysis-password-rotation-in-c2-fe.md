# C2 Traffic and Protocol Analysis - Password Rotation in C2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06E99A1C51A5D736`
> Repository: ljagiello/ctf-skills
> Original path: ctf-malware/c2-and-protocols.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#password-rotation-in-c2
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

C2 uses rotating passwords based on time/sequence

## Concept

Apply the documented Password Rotation in C2 technique when a challenge shows the same pattern.

## Objective

Apply the documented Password Rotation in C2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- C2 uses rotating passwords based on time/sequence
- Password Rotation in C2

## Tools

python

## Phases

### analysis: Recognize Password Rotation in C2

C2 uses rotating passwords based on time/sequence

### exploitation: Password Rotation in C2

Apply the documented password rotation in c2 technique with challenge-specific parameters and inspect the result.

```python
def get_current_password(timestamp):
    # Password changes every hour
    hour_bucket = timestamp // 3600
    return hashlib.sha256(f"".encode()).digest()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-malware/c2-and-protocols.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#password-rotation-in-c2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
