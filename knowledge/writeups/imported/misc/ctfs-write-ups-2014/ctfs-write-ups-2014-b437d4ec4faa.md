# CSAW CTF 2014: bo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-923F5A42CC387572`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/bo/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/bo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

The provided bo file is an ELF executable: This may not be the intended solution, but simply looking for ASCII strings in the binary reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_. The flag is exploitation_is_easy!.

## Concept

The provided bo file is an ELF executable: This may not be the intended solution, but simply looking for ASCII strings in the binary reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_. The flag is exploitation_is_easy!.

## Objective

Reproduce the documented solution for CSAW CTF 2014: bo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, strings, file

## Phases

### analysis: Write-up

The provided bo file is an ELF executable: This may not be the intended solution, but simply looking for ASCII strings in the binary reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_. The flag is exploitation_is_easy!.

```bash
file bo
bo: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, not stripped
```

**Expected:** reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_.

### analysis: Write-up (command 2)

The provided bo file is an ELF executable: This may not be the intended solution, but simply looking for ASCII strings in the binary reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_. The flag is exploitation_is_easy!.

```bash
strings bo | grep 'flag'
<REDACTED_FLAG>
```

**Expected:** reveals the flag: Alternatively, you could open the file in IDA (which is what the challenge actually suggests if you run it) and click _View_ → _Open Subviews_ → _Strings_.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/bo/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/bo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
