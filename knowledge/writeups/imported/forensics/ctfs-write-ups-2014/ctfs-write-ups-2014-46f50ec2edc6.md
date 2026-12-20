# CSAW CTF 2014: dumpster diving

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-034B726233F7F27D`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/dumpster-diving/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/dumpster-diving/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

The flag is <REDACTED_HASH> (which, by the way, happens to be the MD5 hash of the string memory).

## Concept

The flag is <REDACTED_HASH> (which, by the way, happens to be the MD5 hash of the string memory).

## Objective

Reproduce the documented solution for CSAW CTF 2014: dumpster diving and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file

## Phases

### analysis: Write-up

The flag is <REDACTED_HASH> (which, by the way, happens to be the MD5 hash of the string memory).

```bash
file firefox.mem.zip
firefox.mem.zip: Zip archive data, at least v2.0 to extract

unzip firefox.mem.zip
Archive:  firefox.mem.zip
  inflating: firefox.mem

file firefox.mem
firefox.mem: ELF 64-bit LSB core file x86-64, version 1 (SYSV), SVR4-style, from '/usr/lib/firefox/firefox'

strings firefox.mem | grep '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/dumpster-diving/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/dumpster-diving/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
