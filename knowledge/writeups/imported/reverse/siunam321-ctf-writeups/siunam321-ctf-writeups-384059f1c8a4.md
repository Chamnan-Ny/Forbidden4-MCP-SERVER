# C Stands For C

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A21FAC17AF7A6446`
> Repository: siunam321/CTF-Writeups
> Original path: PwnMe-2023-8-bits/Reverse/C-Stands-For-C/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Reverse/C-Stands-For-C/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** PwnMe 2023 8 Bits
**Difficulty:** 

## Description

306 solves / 50 points Difficulty: Intro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

306 solves / 50 points Difficulty: Intro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for C Stands For C and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

strings, file, cyberchef

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's an ELF 64-bit executable, and it's not stripped. We can try to run that executable: That being said, we need to find the correct password. To do so, I'll use strings command in Linux to list out all the strings inside that binary: Right off the bat, we see a string that looks like a flag. However, it's being rotated. We can use CyberChef to rotate it back: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/C-Stands-For-C)-[2023.05.06|14:10:26(HKT)]
└> file c_stands_for_c
c_stands_for_c: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=6e85bb68ae41114c0b985f48263414ae9c715507, for GNU/Linux 3.2.0, not stripped
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/C-Stands-For-C)-[2023.05.06|14:10:28(HKT)]
└> chmod +x c_stands_for_c
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/C-Stands-For-C)-[2023.05.06|14:11:52(HKT)]
└> strings c_stands_for_c
[...]
Hi, please provide the password:
<REDACTED_SECRET>
Welcome to the shop.
Who are you? What is your purpose here?
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's an ELF 64-bit executable, and it's not stripped. We can try to run that executable: That being said, we need to find the correct password. To do so, I'll use strings command in Linux to list out all the strings inside that binary: Right off the bat, we see a string that looks like a flag. However, it's being rotated. We can use CyberChef to rotate it back: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/C-Stands-For-C)-[2023.05.06|14:10:30(HKT)]
└> ./c_stands_for_c
Hi, please provide the password:
idk
Who are you? What is your purpose here?
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/C-Stands-For-C)-[2023.05.06|14:11:52(HKT)]
└> strings c_stands_for_c
[...]
Hi, please provide the password:
<REDACTED_SECRET>
Welcome to the shop.
Who are you? What is your purpose here?
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PwnMe-2023-8-bits/Reverse/C-Stands-For-C/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Reverse/C-Stands-For-C/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
