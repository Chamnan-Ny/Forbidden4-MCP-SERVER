# readable (pwn 300)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E165E612BA8CDCC`
> Repository: pwning/public-writeup
> Original path: hitcon2015/pwn300-readable/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn300-readable/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

The program is *really* simple. It reads 32 bytes into a 16-byte stack buffer. This gives us full control of the buffer, saved rbp, and return address.

## Concept

The program is *really* simple. It reads 32 bytes into a 16-byte stack buffer. This gives us full control of the buffer, saved rbp, and return address.

## Objective

Reproduce the documented solution for readable (pwn 300) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bugs

## Tools

netcat

## Phases

### analysis: The bugs

The program is *really* simple. It reads 32 bytes into a 16-byte stack buffer. This gives us full control of the buffer, saved rbp, and return address.

```c
ssize_t __fastcall main(__int64 a1, char **a2, char **a3)
{
  char buf[16]; // [sp+0h] [bp-10h]@1

  return read(0, buf, 32uLL);
}
```

**Expected:** gives us full control of the buffer, saved rbp, and return address.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/pwn300-readable/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/pwn300-readable/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
