# Load — Pwnable Challenge — Writeup by Corwin de Boor (@strikeskids)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7505208154F8207`
> Repository: pwning/public-writeup
> Original path: twctf2018/load/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/load/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

A service that allows you to any section of bytes from a file of your choice into memory. It immediately exits afterwards.

## Concept

A service that allows you to any section of bytes from a file of your choice into memory. It immediately exits afterwards.

## Objective

Reproduce the documented solution for Load — Pwnable Challenge — Writeup by Corwin de Boor (@strikeskids) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file

## Phases

### exploitation: Solution

There is simple buffer overflow if you specify too large of a size to read from the file. If we read from /proc/self/fd/0 (/dev/stdin), then we are able to send data of our choice as the "file". Because stdio is closed before returning, we construct a ROP chain to connect to our local server. We are able to store needed constants and strings in the "filename" in memory by appending data after the nul with fgets. There is no syscall gadget and no provided libc, but we know that read has a syscall

**Expected:** returning, we construct a ROP chain to connect to our local server.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/load/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/load/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
