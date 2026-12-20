# Nullbyte Overflow/Off by Null

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E61D654AAD957CA`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/Heap/GLIBC 2.27/Nullbyte Overflow/README.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.27/Nullbyte%20Overflow/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Collection
**Difficulty:** 

## Description

Public ctf collection write-up for Nullbyte Overflow/Off by Null.

## Concept

Public ctf collection write-up for Nullbyte Overflow/Off by Null.

## Objective

Reproduce the documented solution for Nullbyte Overflow/Off by Null and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
++++++++++++++++++++++++++++++++
|             |         0x91  |  <---  0x91, wherre 1 denotes the PREV_INUSE flag
++++++++++++++++++++++++++++++++
|                              |
|             AAAAA            |
|                              |
++++++++++++++++++++++++++++++++
|             |         0x101  |  <---  0x101, wherre 1 denotes the PREV_INUSE flag is enabled
++++++++++++++++++++++++++++++++
|                              |
|             BBBBB            |
|                              |
++++++++++++++++++++++++++++++++

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
++++++++++++++++++++++++++++++++
|             |         0x91  |  <---  0x91, wherre 1 denotes the PREV_INUSE flag
++++++++++++++++++++++++++++++++
|                              |
|             AAAAA            |
|                              |
++++++++++++++++++++++++++++++++
|             |         0x100  |  <---  0x100, wherre  denotes the PREV_INUSE flag is disabled
++++++++++++++++++++++++++++++++
|                              |
|             BBBBB            |
|                              |
++++++++++++++++++++++++++++++++

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/Heap/GLIBC 2.27/Nullbyte Overflow/README.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Heap/GLIBC%202.27/Nullbyte%20Overflow/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
