# ASIS Cyber Security Contest Finals 2014: How much exactly?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01971811EA65FE75`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/how-much-exactly/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/how-much-exactly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Googling for ‘4046925’ leads to NSA DOCID: 4046925 Untangling the Web: A Guide to Internet Research. Searching that document for “instant messaging” (IM), we find: Instant messaging generates five billion messages a day (750GB), or 274 Terabytes a year. The flag is ASIS\_d947bf06a885db0d477d707121934ff8.

## Concept

Googling for ‘4046925’ leads to NSA DOCID: 4046925 Untangling the Web: A Guide to Internet Research. Searching that document for “instant messaging” (IM), we find: Instant messaging generates five billion messages a day (750GB), or 274 Terabytes a year. The flag is ASIS\_d947bf06a885db0d477d707121934ff8.

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: How much exactly? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

Googling for ‘4046925’ leads to NSA DOCID: 4046925 Untangling the Web: A Guide to Internet Research. Searching that document for “instant messaging” (IM), we find: Instant messaging generates five billion messages a day (750GB), or 274 Terabytes a year. The flag is ASIS\_d947bf06a885db0d477d707121934ff8.

```bash
md5 -s '274'
MD5 ("274") = d947bf06a885db0d477d707121934ff8
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/how-much-exactly/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/how-much-exactly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
