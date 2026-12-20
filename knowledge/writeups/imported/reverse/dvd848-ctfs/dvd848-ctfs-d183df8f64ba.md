# ZigZag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79FC2F67368E78FF`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/ZigZag.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/ZigZag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Some binaries are zigzag A binary file was attached.

## Concept

Some binaries are zigzag A binary file was attached.

## Objective

Reproduce the documented solution for ZigZag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file

## Phases

### exploitation: Solution

Let's run strings on the file: Let's print the string with a bash snippet:

```bash
root@kali:/media/sf_CTFs/technion/ZigZag# strings ./zigzag | grep "#" | while read line; do for (( i=0; i<${#line}; i++ )); do char=${line:$i:1}; if [ "$char" != "#" ]; then echo -n "$char"; fi; done; done && echo "}"
<REDACTED_FLAG>
```

**Expected:** root@kali:/media/sf_CTFs/technion/ZigZag# strings ./zigzag | head -n 40
/lib64/ld-linux-x86-64.so.2
libc.so.6
__cxa_finalize
__libc_start_main
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
u+UH
[]A\A]A^A_
c############
#s###########
##t##########
###e#########
####c########
#####h#######
######n######
########i####
#########o###
##########n##
############{
###########4#
##########d##
#########V###
########3####
#######n#####
######c######
#####3#######
####d########
###_#########
##s##########
#7###########
r############
#i###########
##N##########
###g#########
####s########
:*3$"
GCC: (Ubuntu 9.3.0-17ubuntu1~20.04) 9.3.0
crtstuff.c

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/ZigZag.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/ZigZag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
