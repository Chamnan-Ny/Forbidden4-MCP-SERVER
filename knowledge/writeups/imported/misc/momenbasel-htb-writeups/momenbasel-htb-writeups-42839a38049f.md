# Sink

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA70E71C1D022F19`
> Repository: momenbasel/htb-writeups
> Original path: machines/insane/Sink/README.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/machines/insane/Sink/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hack The Box
**Difficulty:** insane

## Description

Sink is an Insane Linux machine featuring HTTP request smuggling through a HAProxy/Gunicorn desync to hijack admin sessions, followed by exploitation of a Gitea instance containing AWS secrets. Privilege escalation involves abusing AWS Secrets Manager and KMS to decrypt sensitive credentials.

## Concept

Sink is an Insane Linux machine featuring HTTP request smuggling through a HAProxy/Gunicorn desync to hijack admin sessions, followed by exploitation of a Gitea instance containing AWS secrets. Privilege escalation involves abusing AWS Secrets Manager and KMS to decrypt sensitive credentials.

## Objective

Reproduce the documented solution for Sink and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HTTP Request Smuggling (CL.TE desync)
- HAProxy / Gunicorn misconfiguration
- Session hijacking via smuggled requests
- Gitea repository enumeration
- AWS Secrets Manager enumeration
- AWS KMS key decryption
- Cloud credential chaining

## Tools

git

## Phases

### analysis: External Writeup

Full Writeup by 0xMMN

### exploitation: Attack Path Overview

1. Enumeration - Discover HAProxy fronting a Gunicorn backend with a web application 2. HTTP Request Smuggling - Exploit CL.TE desync between HAProxy and Gunicorn to smuggle requests and steal admin session cookies 3. Admin Access - Use hijacked session to access admin panel, discover Gitea credentials 4. Gitea Exploitation - Enumerate Gitea repositories, find AWS access keys and secrets in commit history 5. AWS Secrets Manager - Use discovered AWS credentials to list and retrieve secrets from A

## Lessons Learned

- HTTP request smuggling remains a critical vulnerability in proxy/backend architectures
- Secrets stored in version control (even private repos) can be extracted from git history
- AWS credential chains across services (IAM -> Secrets Manager -> KMS) can lead to full compromise
- HAProxy and Gunicorn have known desync issues when Content-Length and Transfer-Encoding headers conflict

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `machines/insane/Sink/README.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/machines/insane/Sink/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
