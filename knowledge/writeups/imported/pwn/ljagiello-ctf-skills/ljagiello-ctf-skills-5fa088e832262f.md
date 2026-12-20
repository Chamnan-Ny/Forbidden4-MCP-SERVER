# BookWriter — pwnable.tw (500 pts) - Key Constraints for Top Chunk Size

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7334B39AA4F0527A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/bookwriter.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bookwriter.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap note-taking binary (x86-64, Full RELRO, NX, Stack Canary, PIE disabled) built against glibc 2.23. The program manages an "author" name and up to 8 pages of dynamically allocated text. There is no free/delete operation — the only way to get chunks into the free lists is via the House of Orange technique (corrupting the top chunk size to trick sysmalloc into freeing the old top).

## Concept

A heap note-taking binary (x86-64, Full RELRO, NX, Stack Canary, PIE disabled) built against glibc 2.23. The program manages an "author" name and up to 8 pages of dynamically allocated text. There is no free/delete operation — the only way to get chunks into the free lists is via the House of Orange technique (corrupting the top chunk size to trick sysmalloc into freeing the old top).

## Objective

Apply the documented Key Constraints for Top Chunk Size technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap note-taking binary (x86-64, Full RELRO, NX, Stack Canary, PIE disabled) built against glibc 2.23. The program manages an "author" name and up to 8 pages of dynamically alloc
- Challenge Overview
- Note that page_ptrs[8] (at 0x6020E0) aliases page_sizes[0]. This is the key to the off-by-one index trick.
- Global Data Layout (BSS)
- When corrupting the top chunk size, it must satisfy (sysmalloc checks):
- Key Constraints for Top Chunk Size

## Tools

checksec

## Phases

### analysis: Recognize Key Constraints for Top Chunk Size

When corrupting the top chunk size, it must satisfy (sysmalloc checks):

### exploitation: Key Constraints for Top Chunk Size

Apply the documented key constraints for top chunk size technique with challenge-specific parameters and inspect the result.

**Expected:** 1. (old_top + old_size) must be page-aligned (0x1000)
2. old_size > MINSIZE (0x20)
3. old_size has PREV_INUSE bit set (LSB = 1)
4. old_size < requested_size (so sysmalloc triggers)

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/bookwriter.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bookwriter.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bookwriter.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bookwriter.md#global-data-layout-bss
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bookwriter.md#key-constraints-for-top-chunk-size

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
