# HEEEEEEERE'S Johnny!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3A05688FEB40418`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Cryptography/HEEEEEEERE'S Johnny!/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/HEEEEEEERE'S%20Johnny!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Okay, so we found some important looking files on a linux computer. Maybe they can be used to get a password to the process. Connect with nc 2018shell1.picoctf.com 5221. Files can be found here: passwd shadow.

## Concept

Okay, so we found some important looking files on a linux computer. Maybe they can be used to get a password to the process. Connect with nc 2018shell1.picoctf.com 5221. Files can be found here: passwd shadow.

## Objective

Reproduce the documented solution for HEEEEEEERE'S Johnny! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, file, john

## Phases

### exploitation: Solution

Do john --wordlist=rockyou.txt shadow The file _rockyou.txt_ can be found from _/usr/share/wordlists/rockyou.txt.gz_. Extract the file by doing gzip -d rockyou.txt.gz Connect to service and enter in credentials to get the flag.

```bash
nc 2018shell1.picoctf.com 5221
Username: root
Password: <REDACTED_SECRET>
<REDACTED_FLAG>
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Cryptography/HEEEEEEERE'S Johnny!/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/HEEEEEEERE'S%20Johnny!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
