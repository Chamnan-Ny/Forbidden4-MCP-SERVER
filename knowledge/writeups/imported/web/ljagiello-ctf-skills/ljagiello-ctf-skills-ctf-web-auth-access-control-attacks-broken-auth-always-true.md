# CTF Web - Auth & Access Control Attacks - Broken Auth: Always-True Hash Check (0xFun 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCAB92FA1E057AAC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#broken-auth-always-true-hash-check-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Auth function uses if sha256(user_input) instead of comparing hash to expected value.

## Concept

Apply the documented Broken Auth: Always-True Hash Check (0xFun 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Broken Auth: Always-True Hash Check (0xFun 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Auth function uses if sha256(user_input) instead of comparing hash to expected value.
- Broken Auth: Always-True Hash Check (0xFun 2026)

## Tools

python

## Phases

### analysis: Recognize Broken Auth: Always-True Hash Check (0xFun 2026)

Auth function uses if sha256(user_input) instead of comparing hash to expected value.

### exploitation: Broken Auth: Always-True Hash Check (0xFun 2026)

Apply the documented broken auth: always-true hash check (0xfun 2026) technique with challenge-specific parameters and inspect the result.

```python
# VULNERABLE:
if sha256(password.encode()).hexdigest():  # Always truthy (non-empty string)
    grant_access()

# CORRECT:
if sha256(password.encode()).hexdigest() == expected_hash:
    grant_access()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#broken-auth-always-true-hash-check-0xfun-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
