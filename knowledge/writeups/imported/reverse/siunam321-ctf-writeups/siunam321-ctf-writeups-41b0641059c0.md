# Cats At Play

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60397964B677017B`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Reversing/Cats-At-Play/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Reversing/Cats-At-Play/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

My cat has decided to become a programmer. What a silly guy!

## Concept

My cat has decided to become a programmer. What a silly guy!

## Objective

Reproduce the documented solution for Cats At Play and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

strings, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's an 32-bit executable for Windows. As the challenge's title suggested, let's use strings and grep to find the flag! The strings will list out all the strings inside that file. The grep -E '^RS' will grab anything that starts with RS. Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Reversing/Cats-At-Play)-[2023.04.01|18:39:26(HKT)]
└> file meow.exe
meow.exe: PE32 executable (console) Intel 80386, for MS Windows, 4 sections
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's an 32-bit executable for Windows. As the challenge's title suggested, let's use strings and grep to find the flag! The strings will list out all the strings inside that file. The grep -E '^RS' will grab anything that starts with RS. Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Reversing/Cats-At-Play)-[2023.04.01|18:40:44(HKT)]
└> strings meow.exe | grep -E '^RS'
<REDACTED_FLAG>
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Reversing/Cats-At-Play/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Reversing/Cats-At-Play/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
