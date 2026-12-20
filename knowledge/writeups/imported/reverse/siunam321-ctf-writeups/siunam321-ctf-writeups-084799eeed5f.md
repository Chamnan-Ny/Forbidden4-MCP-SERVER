# Needle in a Haystack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBD60056759E07E2`
> Repository: siunam321/CTF-Writeups
> Original path: Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Needle in a Haystack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

strings, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack)-[2023.03.19|13:57:54(HKT)]
└> file rev_needle_haystack.zip
rev_needle_haystack.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack)-[2023.03.19|13:57:56(HKT)]
└> unzip rev_needle_haystack.zip
Archive:  rev_needle_haystack.zip
   creating: rev_needle_haystack/
  inflating: rev_needle_haystack/haystack
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)]
└> strings haystack
[...]
cyunkro
kroucaloc,
<REDACTED_FLAG>
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:17(HKT)]
└> file haystack
haystack: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=4c6530f229889e6e1a1fe1e2f57add742ef51fd8, for GNU/Linux 3.2.0, not stripped
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)]
└> strings haystack
[...]
cyunkro
kroucaloc,
<REDACTED_FLAG>
[...]

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: The haystack file is a 64-bit ELF executable, and it's not stripped. Let's try to run that! Hmm... Looks like it's fetching some string from the executable?? If so, we can use strings to list out all the strings in that executable: We found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:07(HKT)]
└> ./haystack
Hit enter to select a recording:
..."vayurjol"
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/rev_needle_haystack)-[2023.03.19|13:58:13(HKT)]
└> strings haystack
[...]
cyunkro
kroucaloc,
<REDACTED_FLAG>
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Reversing/Needle-in-a-Haystack/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
