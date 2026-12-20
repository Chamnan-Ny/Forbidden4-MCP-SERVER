# pwn230 search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-971F2B23680EC187`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/pwn230-search/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn230-search/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Ever wanted to search through real life? Well this won't help, but it will let you search strings. Find it at search-engine-qgidg858.9447.plumbing port 9447. search [md5sum=bf61fbb8fa7212c814b2607a81a84adf]

## Concept

Ever wanted to search through real life? Well this won't help, but it will let you search strings. Find it at search-engine-qgidg858.9447.plumbing port 9447. search [md5sum=bf61fbb8fa7212c814b2607a81a84adf]

## Objective

Reproduce the documented solution for pwn230 search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

strings

## Phases

### exploitation: Exploit

We can leak stack addresses via the read_int bug, heap addresses by freeing two consecutive small sentences ("fastbin" sized, i.e. less than 128 bytes total), and libc addresses by freeing a larger sentence ("smallbin" sized). Thus, we can fully defeat ASLR. Note that we can search for a deleted sentence by searching for a word containing all nulls, provided the sentence starts with a non-null (for a freed chunk, this means the chunk must not be at the end of the free list). We can abuse the dou

**Expected:** The result is the free chain [head]->a->b->c->NULL.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/pwn230-search/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn230-search/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
