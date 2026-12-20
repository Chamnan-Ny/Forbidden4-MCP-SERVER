# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - CI/CD Variable Credential Theft (Barrier HTB)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CD94F16CC1DA917`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-infra.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#cicd-variable-credential-theft-barrier-htb
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

CI/CD (Continuous Integration/Continuous Deployment) variable settings store secrets (API tokens, passwords) readable by project admins. These are often admin-level tokens for connected services (authentik, Vault, AWS). Key insight: CI/CD variables frequently contain service account tokens with elevated privileges. A GitLab project admin can read all CI/CD variables, which may include tokens for identity providers, secret stores, or cloud platforms.

## Concept

Apply the documented CI/CD Variable Credential Theft (Barrier HTB) technique when a challenge shows the same pattern.

## Objective

Apply the documented CI/CD Variable Credential Theft (Barrier HTB) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- CI/CD (Continuous Integration/Continuous Deployment) variable settings store secrets (API tokens, passwords) readable by project admins. These are often admin-level tokens for conn
- CI/CD Variable Credential Theft (Barrier HTB)

## Phases

### analysis: Recognize CI/CD Variable Credential Theft (Barrier HTB)

CI/CD (Continuous Integration/Continuous Deployment) variable settings store secrets (API tokens, passwords) readable by project admins. These are often admin-level tokens for connected services (authentik, Vault, AWS). Key insight: CI/CD variables frequently contain service account tokens with elevated privileges. A GitLab project admin can read all CI/CD variables, which may include tokens for identity providers, secret stores, or cloud platforms.

### exploitation: CI/CD Variable Credential Theft (Barrier HTB)

Apply the documented ci/cd variable credential theft (barrier htb) technique with challenge-specific parameters and inspect the result.

```bash
# GitLab: Settings -> CI/CD -> Variables (visible to project admins)
# GitHub: Settings -> Secrets and variables -> Actions
# Jenkins: Manage Jenkins -> Credentials
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-infra.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#cicd-variable-credential-theft-barrier-htb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
