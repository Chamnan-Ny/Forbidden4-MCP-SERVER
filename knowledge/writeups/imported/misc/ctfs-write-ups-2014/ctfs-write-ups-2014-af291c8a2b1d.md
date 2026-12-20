# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA6867987E04C605`
> Repository: ctfs/write-ups-2014
> Original path: 9447-ctf-2014/no-strings-attached/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/no-strings-attached/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

Public 9447 ctf 2014 write-up for Imported HTML.

## Concept

Public 9447 ctf 2014 write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** This `authenticate` later calls a `decrypt` function:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Let's jump to the state after the `decrypt` function call using `gdb`!

Since return values and pointers to memory, where values are located, is saved in the EAX register - as by [x86 C convention](http://en.wikibooks.org/wiki/X86_Disassembly/Calling_Conventions#CDECL), it is always a good guess to look at the content of this register:

The content looks like a hexadecimal ASCII string, let's extract it and convert it to a readable character string:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
The flag is `<REDACTED_FLAG>`.

## Other write-ups and resources

*

*

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `9447-ctf-2014/no-strings-attached/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/no-strings-attached/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
