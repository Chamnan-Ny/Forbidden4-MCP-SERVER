# Record

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F0F0B41E2B800DA`
> Repository: blackviking27/CTFs
> Original path: HeroCTF 2021/Record_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/Record_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** HeroCTF 2021
**Difficulty:** 

## Description

I started with looking for other subdomains but didn't find anything, so I started looking at the dns record of the domain heroctf.fr and found the flag in the TXT record. You can use this command to get the flag dig heroctf.fr TXT Or use this website, https://dnsdumpster.com/

## Concept

I started with looking for other subdomains but didn't find anything, so I started looking at the dns record of the domain heroctf.fr and found the flag in the TXT record. You can use this command to get the flag dig heroctf.fr TXT Or use this website, https://dnsdumpster.com/

## Objective

Reproduce the documented solution for Record and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

dig

## Phases

### exploitation: Solution

I started with looking for other subdomains but didn't find anything, so I started looking at the dns record of the domain heroctf.fr and found the flag in the TXT record. You can use this command to get the flag dig heroctf.fr TXT Or use this website, https://dnsdumpster.com/

## Source

- Repository: `blackviking27/CTFs`
- Path: `HeroCTF 2021/Record_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/Record_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
