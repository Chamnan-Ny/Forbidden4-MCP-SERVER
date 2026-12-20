# ASIS Cyber Security Contest Finals 2014: Lottery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48EA1B2256AA2572`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/lottery/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/lottery/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

The web site says: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special prizes are awarded. You are the 717 visitor Don't hack cookies, we are alive :) The site sets a cookie named Visitor with the following contents: This is the base64-encoded version of the string 717:788d986905533aba051261497ecffcbb, i.e., the visitor count followed by the MD5 hash for that number. What is the MD5 hash for 1234567890? So, let’s set the cookie value to the base64-encoded version of: …which is: Refreshing the page now reveals the following message: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special priz

## Concept

The web site says: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special prizes are awarded. You are the 717 visitor Don't hack cookies, we are alive :) The site sets a cookie named Visitor with the following contents: This is the base64-encoded version of the string 717:788d986905533aba051261497ecffcbb, i.e., the visitor count followed by the MD5 hash for that number. What is the MD5 hash for 1234567890? So, let’s set the cookie value to the base64-encoded version of: …which is: Refreshing the page now reveals the following message: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special priz

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Lottery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Phases

### analysis: Write-up

The web site says: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special prizes are awarded. You are the 717 visitor Don't hack cookies, we are alive :) The site sets a cookie named Visitor with the following contents: This is the base64-encoded version of the string 717:788d986905533aba051261497ecffcbb, i.e., the visitor count followed by the MD5 hash for that number. What is the MD5 hash for 1234567890? So, let’s set the cookie value to the ba

```bash
md5 -s '1234567890'
MD5 ("1234567890") = e807f1fcf82d132f9bb018ca6738a19f
```

**Expected:** NzE3Ojc4OGQ5ODY5MDU1MzNhYmEwNTEyNjE0OTdlY2ZmY2Ji
...
1234567890:e807f1fcf82d132f9bb018ca6738a19f

### analysis: Write-up (command 2)

The web site says: The 1234567890th visitor, the prize awarded. Anyone who has visited our site is the 1234567890th Special prizes are awarded. You are the 717 visitor Don't hack cookies, we are alive :) The site sets a cookie named Visitor with the following contents: This is the base64-encoded version of the string 717:788d986905533aba051261497ecffcbb, i.e., the visitor count followed by the MD5 hash for that number. What is the MD5 hash for 1234567890? So, let’s set the cookie value to the ba

```bash
base64 <<< '1234567890:e807f1fcf82d132f9bb018ca6738a19f'
MTIzNDU2Nzg5MDplODA3ZjFmY2Y4MmQxMzJmOWJiMDE4Y2E2NzM4YTE5Zgo=
```

**Expected:** NzE3Ojc4OGQ5ODY5MDU1MzNhYmEwNTEyNjE0OTdlY2ZmY2Ji
...
1234567890:e807f1fcf82d132f9bb018ca6738a19f

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/lottery/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/lottery/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
