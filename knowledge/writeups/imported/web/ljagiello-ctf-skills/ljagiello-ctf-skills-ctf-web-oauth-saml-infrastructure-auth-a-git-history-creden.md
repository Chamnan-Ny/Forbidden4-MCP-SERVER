# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Git History Credential Leakage (Barrier HTB)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFF9F6BBAD20164D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-infra.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#git-history-credential-leakage-barrier-htb
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Secrets removed in later commits remain in git history. Search the full diff history for deleted credentials: Key insight: git log -p --all -S "keyword" searches every commit diff for any string, including deleted secrets. Always check first commits and removed files.

## Concept

Apply the documented Git History Credential Leakage (Barrier HTB) technique when a challenge shows the same pattern.

## Objective

Apply the documented Git History Credential Leakage (Barrier HTB) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Secrets removed in later commits remain in git history. Search the full diff history for deleted credentials: Key insight: git log -p --all -S "keyword" searches every commit diff
- Git History Credential Leakage (Barrier HTB)

## Tools

git

## Phases

### analysis: Recognize Git History Credential Leakage (Barrier HTB)

Secrets removed in later commits remain in git history. Search the full diff history for deleted credentials: Key insight: git log -p --all -S "keyword" searches every commit diff for any string, including deleted secrets. Always check first commits and removed files.

### exploitation: Git History Credential Leakage (Barrier HTB)

Apply the documented git history credential leakage (barrier htb) technique with challenge-specific parameters and inspect the result.

```bash
git log --all --oneline
git show 
# Search all history for a keyword across all branches:
git log -p --all -S "password"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-infra.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#git-history-credential-leakage-barrier-htb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
