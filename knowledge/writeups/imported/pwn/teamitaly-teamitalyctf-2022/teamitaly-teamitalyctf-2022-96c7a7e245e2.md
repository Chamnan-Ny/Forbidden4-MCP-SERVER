# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1E0FECE0FC7F31C`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: MMM/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/MMM/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

What's a better CTF challenge than an half-finished, buggy software? Of course an half-finished, buggy software that lets you create NFTs! ~~(No guarantees)~~ Btw I forgot the private key to flag.txt, can you retrieve that for me?

## Concept

What's a better CTF challenge than an half-finished, buggy software? Of course an half-finished, buggy software that lets you create NFTs! ~~(No guarantees)~~ Btw I forgot the private key to flag.txt, can you retrieve that for me?

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, pwntools, gdb, file

## Phases

### exploitation: Solution

The vulnerability was a simple TOCTOU on the size of the file that has to be read from disk. First, a buffer the size of the file minus 0x24 (the size of the token and the item price, contained in the file alongside the item description). Then a blocking function is called, which asks for the token and continues only if it is correct. Finally, the description is fully read in the previously allocated buffer. Note that the file also gets closed and reopened with read-write permissions if the toke

```bash
Make your selection:
|     Item ID: ../../../../../../../../flag.txt
|     Item secret token: <REDACTED_SECRET>
|     Item price: 1752457074
|     Item description:
         4n_m05t_t0_533_1f_y0u_c4n_r3p4ck_1nt5}
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `MMM/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/MMM/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
