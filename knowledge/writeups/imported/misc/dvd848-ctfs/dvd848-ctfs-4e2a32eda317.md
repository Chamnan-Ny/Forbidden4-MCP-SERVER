# you can't see me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C401FD4F33917CD5`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/you can't see me.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/you%20can't%20see%20me.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

'...reading transmission... Y.O.U. .C.A.N.'.T. .S.E.E. .M.E. ...transmission ended...' Maybe something lies in /problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f.

## Concept

'...reading transmission... Y.O.U. .C.A.N.'.T. .S.E.E. .M.E. ...transmission ended...' Maybe something lies in /problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f.

## Objective

Reproduce the documented solution for you can't see me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

file

## Phases

### exploitation: Solution:

Listing the given directory shows one file: However, we can't cat it easily due to its name: grep-ing an empty string worked instead: Pressing [tab] after cat in order to autocomplete the file name would also do the trick:

```bash
user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ grep -r "" .
./.  :<REDACTED_FLAG>
```

**Expected:** user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ ls -la
total 60
drwxr-xr-x   2 root       root        4096 Sep 28 08:35 .
-rw-rw-r--   1 hacksports hacksports    57 Sep 28 08:35 .
drwxr-x--x 571 root       root       53248 Sep 30 03:52 ..
...
user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ cat .
cat: .: Is a directory

### exploitation: Solution: (command 2)

Listing the given directory shows one file: However, we can't cat it easily due to its name: grep-ing an empty string worked instead: Pressing [tab] after cat in order to autocomplete the file name would also do the trick:

```bash
user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ cat .\ \
<REDACTED_FLAG>
```

**Expected:** user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ ls -la
total 60
drwxr-xr-x   2 root       root        4096 Sep 28 08:35 .
-rw-rw-r--   1 hacksports hacksports    57 Sep 28 08:35 .
drwxr-x--x 571 root       root       53248 Sep 30 03:52 ..
...
user@pico-2018-shell-3:/problems/you-can-t-see-me_4_8bd1412e56df49a3c3757ebeb7ead77f$ cat .
cat: .: Is a directory

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/you can't see me.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/you%20can't%20see%20me.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
