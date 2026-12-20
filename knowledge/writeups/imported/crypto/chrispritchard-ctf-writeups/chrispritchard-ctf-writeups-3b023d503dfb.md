# KotH Hackers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DF0BA8A016B5186`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/kothhackers.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/kothhackers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** TryHackMe
**Difficulty:** 

## Description

ftp allowed anonymous access, and the flag was in the file .flag: <REDACTED_FLAG> also under ftp was a note file containing:

## Concept

ftp allowed anonymous access, and the flag was in the file .flag: <REDACTED_FLAG> also under ftp was a note file containing:

## Objective

Reproduce the documented solution for KotH Hackers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag 1: FTP

## Tools

file, john

## Phases

### flag_recovery: Flag 1: FTP

ftp allowed anonymous access, and the flag was in the file .flag: <REDACTED_FLAG> also under ftp was a note file containing:

Documented artifact:
Note:
Any users with passwords in this list:
love
sex
god
secret
will be subject to an immediate disciplinary hearing.
Any users with other weak passwords will be complained at, loudly.
These users are:
rcampbell:Robert M. Campbell:Weak password
gcrawford:Gerard B. Crawford:Exposing crypto keys, weak password
Exposing the company's cryptographic keys is a disciplinary offense.
Eugene Belford, CSO

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/kothhackers.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/kothhackers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
