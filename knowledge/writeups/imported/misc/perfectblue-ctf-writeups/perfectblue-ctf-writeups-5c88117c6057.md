# dtcaas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E7EA59648AE91CE`
> Repository: perfectblue/ctf-writeups
> Original path: 2021/hitcon-ctf-2021/dtcaas/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/hitcon-ctf-2021/dtcaas/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Public 2021 write-up for dtcaas.

## Concept

Reproduce the documented solution for dtcaas and recover the flag.

## Objective

Reproduce the documented solution for dtcaas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

socat, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
if (d.len + ret < d.len)
  die("Overflow reading file into data\n");
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** drwxr-xr-x 2 root   root     4096 Dec  3 15:33 .
drwxr-xr-x 4 root   root     4096 Dec  2 14:15 ..
-rw------- 1 dtcaas dtcaas     50 Dec  2 15:42 .bash_history
-rw-r--r-- 1 root   root       47 Dec  2 15:50 .read_me_4_the_s3cr3t_f1ag
-rwxr-xr-x 1 root   root   505592 Dec  2 14:25 dtc
-rwxr-xr-x 1 root   root      150 Dec  2 14:25 run.sh

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2021/hitcon-ctf-2021/dtcaas/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/hitcon-ctf-2021/dtcaas/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
