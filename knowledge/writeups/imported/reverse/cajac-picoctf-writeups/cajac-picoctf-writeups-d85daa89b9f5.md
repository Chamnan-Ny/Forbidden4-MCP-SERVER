# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16CF2FC64B42D337`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/General_Skills/Static_aint_always_noise.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Static_aint_always_noise.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Public picoctf write-up for Imported HTML.

## Concept

Public picoctf write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

objdump, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Well, assembly code. Let's wait with diving into the details there...

Let's check the strings instead

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** And there, at offset 1020, we have the flag.

If we didn't want to manually go through the file we could `grep` for the flag

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/General_Skills/Static_aint_always_noise.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Static_aint_always_noise.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
