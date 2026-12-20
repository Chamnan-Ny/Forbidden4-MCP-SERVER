---
id: web-and-dns-osint-git-commit-author-mining-for-credentials-hackover-2018
name: Web and DNS OSINT - Git Commit Author Mining for Credentials (Hackover 2018)
description: A challenge mentions a username with no credentials and expects the attacker to pivot to a public repository (GitHub/GitLab/Bitbucket) owned by that user. git shortlog -sne or git log --format="%an " extracts every author email from the commit history — that address is often the valid login username the target service expects, before you attempt any password-reset or SQL-injection flow.
category: osint
triggers: [git commit author mining for credentials hackover 2018, username_investigation, osint, web, dns, git, commit, author, mining, credentials]
tools: [john, git]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-web-and-dns-osint-git-commit-author-mining-for-credentials
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web and DNS OSINT - Git Commit Author Mining for Credentials (Hackover 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-web-and-dns-osint-git-commit-author-mining-for-credentials.json` (`TECH-B95470D3DC8C8C10`)
**Source validation:** `imported`

## When to use

- Git Commit Author Mining for Credentials (Hackover 2018)
- username_investigation
- osint

## Steps

### 1. Recognize Git Commit Author Mining for Credentials (Hackover 2018)

A challenge mentions a username with no credentials and expects the attacker to pivot to a public repository (GitHub/GitLab/Bitbucket) owned by that user. git shortlog -sne or git log --format="%an " extracts every author email from the commit history — that address is often the valid login username the target service expects, before you attempt any password-reset or SQL-injection flow.

### 2. Git Commit Author Mining for Credentials (Hackover 2018)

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

### 3. Git Commit Author Mining for Credentials (Hackover 2018) (implementation 2)

Apply the documented git commit author mining for credentials (hackover 2018) technique with challenge-specific parameters and inspect the result.

```bash
# GitHub-wide enumeration — list every event from a user
gh api "users//events/public" --paginate \
   | jq -r '.[] | .payload.commits[]?.author.email' | sort -u
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
