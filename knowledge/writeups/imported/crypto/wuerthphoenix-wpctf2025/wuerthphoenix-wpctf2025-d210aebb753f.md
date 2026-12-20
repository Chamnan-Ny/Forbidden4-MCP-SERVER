# The Admin's New Credentials

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A1B95A827E1A56C`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/crypto/medium/the-admins-new-credentials/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/crypto/medium/the-admins-new-credentials/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

You have been given a task to access the admin panel of a web application to exfiltrate a secret. However, you do not have any credentials to authenticate yourself with. Can you manage to access the secret without them?

## Concept

You have been given a task to access the admin panel of a web application to exfiltrate a secret. However, you do not have any credentials to authenticate yourself with. Can you manage to access the secret without them?

## Objective

Reproduce the documented solution for The Admin's New Credentials and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
openssl req -x509 -newkey rsa:2048 -keyout fake_admin.pem -out fake_admin.pem -days 365 -nodes -subj "/C=US/ST=Fake/L=Exploit/O=Attacker/CN=admin"
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl --cert fake_admin.pem -k https://:/admin/flag
```

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/crypto/medium/the-admins-new-credentials/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/crypto/medium/the-admins-new-credentials/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
