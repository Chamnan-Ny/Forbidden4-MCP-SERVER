# Follow the Money — Developer Footprint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-128989568D51FC9D`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/CBE Cyber Month CTF/osint/Follow the Money — Developer Footprint.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/osint/Follow%20the%20Money%20—%20Developer%20Footprint.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** BunaByte
**Difficulty:** 

## Description

~ETB 500,000 was moved through six personal accounts, consolidated, and wired out to a shell-company beneficiary, Acme Global Holdings. The payment memo contained no invoice number — only the developer handle habtamu-t-dev.

## Concept

~ETB 500,000 was moved through six personal accounts, consolidated, and wired out to a shell-company beneficiary, Acme Global Holdings. The payment memo contained no invoice number — only the developer handle habtamu-t-dev.

## Objective

Reproduce the documented solution for Follow the Money — Developer Footprint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recover the deleted secret
- Recover the deleted secret (command 2)
- Recover the deleted secret (command 3)

## Tools

file, git

## Phases

### exploitation: Recover the deleted secret

History: The second commit added a real config.ini, which the next commit deleted. Deleting a file does not remove the blob from git history: Blob: 15a2a0f — introduced in 1ba9c1d, "removed" in 54c468b.

```bash
git clone https://github.com/habtamu-t-dev/acme-ledger-tools.git
cd acme-ledger-tools
git log --all --oneline --stat
```

**Expected:** [acme]
operating_account = ETB-ACCT-55120-9
statement_author = habtamu-t-dev
quarter = Q3-2024

; Draft quarterly statement header kept here during migration.
; Title:  Acme Global Q3 2024 Draft
; Author: habtamu-t-dev ([REDACTED])

### exploitation: Recover the deleted secret (command 2)

History: The second commit added a real config.ini, which the next commit deleted. Deleting a file does not remove the blob from git history: Blob: 15a2a0f — introduced in 1ba9c1d, "removed" in 54c468b.

Documented artifact:
54c468b chore: remove committed config, use config.example.ini instead
1ba9c1d temp: add real config for end-of-quarter run (DO NOT PUSH)
d6bf126 initial commit: reconcile tool + example config
09d4239 Initial commit

**Expected:** [acme]
operating_account = ETB-ACCT-55120-9
statement_author = habtamu-t-dev
quarter = Q3-2024

; Draft quarterly statement header kept here during migration.
; Title:  Acme Global Q3 2024 Draft
; Author: habtamu-t-dev ([REDACTED])

### exploitation: Recover the deleted secret (command 3)

History: The second commit added a real config.ini, which the next commit deleted. Deleting a file does not remove the blob from git history: Blob: 15a2a0f — introduced in 1ba9c1d, "removed" in 54c468b.

```bash
git show 1ba9c1d:config.ini
```

**Expected:** [acme]
operating_account = ETB-ACCT-55120-9
statement_author = habtamu-t-dev
quarter = Q3-2024

; Draft quarterly statement header kept here during migration.
; Title:  Acme Global Q3 2024 Draft
; Author: habtamu-t-dev ([REDACTED])

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/CBE Cyber Month CTF/osint/Follow the Money — Developer Footprint.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/CBE%20Cyber%20Month%20CTF/osint/Follow%20the%20Money%20—%20Developer%20Footprint.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
