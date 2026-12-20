# Web and DNS OSINT - Git Commit Author Mining for Credentials (Hackover 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B95470D3DC8C8C10`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#git-commit-author-mining-for-credentials-hackover-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A challenge mentions a username with no credentials and expects the attacker to pivot to a public repository (GitHub/GitLab/Bitbucket) owned by that user. git shortlog -sne or git log --format="%an " extracts every author email from the commit history — that address is often the valid login username the target service expects, before you attempt any password-reset or SQL-injection flow.

## Concept

Apply the documented Git Commit Author Mining for Credentials (Hackover 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Git Commit Author Mining for Credentials (Hackover 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- A challenge mentions a username with no credentials and expects the attacker to pivot to a public repository (GitHub/GitLab/Bitbucket) owned by that user. git shortlog -sne or git
- Git Commit Author Mining for Credentials (Hackover 2018)

## Tools

john, git

## Phases

### analysis: Recognize Git Commit Author Mining for Credentials (Hackover 2018)

A challenge mentions a username with no credentials and expects the attacker to pivot to a public repository (GitHub/GitLab/Bitbucket) owned by that user. git shortlog -sne or git log --format="%an " extracts every author email from the commit history — that address is often the valid login username the target service expects, before you attempt any password-reset or SQL-injection flow.

### exploitation: Git Commit Author Mining for Credentials (Hackover 2018)

Apply the documented git commit author mining for credentials (hackover 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Clone the target's public repo and list every contributor email
git clone https://github.com//.git
cd repo
git shortlog -sne
# 23  John Doe 
#  5  John Doe      ← often the real login

# Pull every historic author at once:
git log --format="%an %n%cn " | sort -u
```

### analysis: Git Commit Author Mining for Credentials (Hackover 2018) (implementation 2)

Apply the documented git commit author mining for credentials (hackover 2018) technique with challenge-specific parameters and inspect the result.

```bash
# GitHub-wide enumeration — list every event from a user
gh api "users//events/public" --paginate \
   | jq -r '.[] | .payload.commits[]?.author.email' | sort -u
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#git-commit-author-mining-for-credentials-hackover-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
