# pwn500 fooddb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93182BB38A0FD914`
> Repository: pwning/public-writeup
> Original path: hitcon2015/pwn500-fooddb/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn500-fooddb/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

Do you want some delicious food ? nc {target_ip} 0xdada fooddb-e303c9bc733ca06044a7bd2b6ea12129 libc-3f6aaa980b58f7c7590dee12d731e099.so.6

## Concept

Do you want some delicious food ? nc {target_ip} 0xdada fooddb-e303c9bc733ca06044a7bd2b6ea12129 libc-3f6aaa980b58f7c7590dee12d731e099.so.6

## Objective

Reproduce the documented solution for pwn500 fooddb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat, strings

## Phases

### exploitation: Exploit

The double-free bug allows us to construct a Food that points at freed memory, and then use the 8-byte overwrite from the first branch of Food::rename to overwrite either the free heap metadata (in glibc, the "forwards" pointer) or the first 8 bytes of some heap structure. I didn't find any particularly useful allocated structures to overwrite (as Food's first 8 bytes are just flags), so I chose to overwrite a free chunk. This allows me to allocate a fake object that overlaps with some real obje

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/pwn500-fooddb/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn500-fooddb/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
