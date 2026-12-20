# IceCTF-2016 : search-40

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1581C3D6F91D4BEA`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/misc/search-40/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/misc/search-40/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

This challenge requires DNS lookup knowledge. DNS (Domain Name System) provides computers information about a specific domain. It is somewhat recognizable as a DNS record, as TXT is one of many DNS record types. Using dig, we can run dig -t TXT search.icec.tf/ to search that domain for TXT records in the DNS. For the long output of the query, check out rawsec's write-up linked below, where you will see the flag is <REDACTED_FLAG>

## Concept

This challenge requires DNS lookup knowledge. DNS (Domain Name System) provides computers information about a specific domain. It is somewhat recognizable as a DNS record, as TXT is one of many DNS record types. Using dig, we can run dig -t TXT search.icec.tf/ to search that domain for TXT records in the DNS. For the long output of the query, check out rawsec's write-up linked below, where you will see the flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for IceCTF-2016 : search-40 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

dig

## Phases

### analysis: Writeup

This challenge requires DNS lookup knowledge. DNS (Domain Name System) provides computers information about a specific domain. It is somewhat recognizable as a DNS record, as TXT is one of many DNS record types. Using dig, we can run dig -t TXT search.icec.tf/ to search that domain for TXT records in the DNS. For the long output of the query, check out rawsec's write-up linked below, where you will see the flag is <REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/misc/search-40/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/misc/search-40/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
