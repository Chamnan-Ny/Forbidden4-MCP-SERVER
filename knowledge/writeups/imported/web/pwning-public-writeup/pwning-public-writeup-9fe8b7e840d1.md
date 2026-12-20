# vimshell — Miscellaneous Problem — Writeup by Artemis Tosini

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13EAEAA3C161D6D9`
> Repository: pwning/public-writeup
> Original path: twctf2018/vimshell/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/vimshell/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We are given a web shell to a copy of vim. They've disabled the Q, g, and colon keys, so that we can't simply run a shell by entering command mode using :!.

## Concept

We are given a web shell to a copy of vim. They've disabled the Q, g, and colon keys, so that we can't simply run a shell by entering command mode using :!.

## Objective

Reproduce the documented solution for vimshell — Miscellaneous Problem — Writeup by Artemis Tosini and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The website shows us a picture of src/normal.c. Several commands have been patched out of the source. However, they kept in ^W, which allows one to enter command mode using ^W :. See src/normal.c: Unfortunately, most browsers do not allow overriding ^W. Our solution was to run this on a Mac, where ^W doesn't do anything by default. Once we have run ^W :, we enter command mode and we can simply ! /bin/sh to run a shell, and find that /flag exists. When we cat the file, we get the flag <REDACTED_FLAG>

```c
/* "CTRL-W :" is the same as typing ":"; useful in a terminal window */
cap->cmdchar = ':';
cap->nchar = NUL;
nv_colon(cap);
```

**Expected:** shows us a picture of src/normal.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/vimshell/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/vimshell/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
