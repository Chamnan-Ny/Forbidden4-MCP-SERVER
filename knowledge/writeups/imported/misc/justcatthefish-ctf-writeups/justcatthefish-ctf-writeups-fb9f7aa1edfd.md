# jump

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0ABA20FF1679059`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/re_jump.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_jump.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Who would have predicted that ARM would become so popular? ※ We confirmed the binary of Jump accepts multiple flags. The SHA-1 of the correct flag is c69bc9382d04f8f3fbb92341143f2e3590a61a08 We're sorry for your patience and inconvenience Jump.tar.gz 2040eea8d701ec57a9f38b204b443487e482c5fe [!NOTE] Initially this note was not available.

## Concept

Who would have predicted that ARM would become so popular? ※ We confirmed the binary of Jump accepts multiple flags. The SHA-1 of the correct flag is c69bc9382d04f8f3fbb92341143f2e3590a61a08 We're sorry for your patience and inconvenience Jump.tar.gz 2040eea8d701ec57a9f38b204b443487e482c5fe [!NOTE] Initially this note was not available.

## Objective

Reproduce the documented solution for jump and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, file, ghidra

## Phases

### exploitation: Solution

Loading file into Ghidra allows us to get the general sense of the ARM assembly. From the strings 'Correct' and 'Incorrect' we can trace our way back to the at address 00400c40 where we can locate the following code: Where we load the address of 0x400a3c to x8. Next we load an offset by x11 value from x10 to x9. We add the two together and we jump there. If we check the values defined at sth_interesting we can see the following: The 198h are a bit mysterious, but if we navigate to the address of

Documented artifact:
00400a3c      adr          x8,0x400a3c
            00400a40      ldrsw        x9,[x10, x11, LSL #0x2]=>switchD_00400a48::sth_interesting
            00400a44      add          x8,x8,x9
            00400a48      br           x8

### exploitation: Solution (command 2)

Loading file into Ghidra allows us to get the general sense of the ARM assembly. From the strings 'Correct' and 'Incorrect' we can trace our way back to the at address 00400c40 where we can locate the following code: Where we load the address of 0x400a3c to x8. Next we load an offset by x11 value from x10 to x9. We add the two together and we jump there. If we check the values defined at sth_interesting we can see the following: The 198h are a bit mysterious, but if we navigate to the address of

Documented artifact:
switchD_00400a48::sth_interesting               XREF[1]:     flag_start:00400a40(*)
            00400ea0 ddw  E8h
            00400ea4 ddw  198h
            00400ea8 ddw  198h
            00400eac ddw  198h
            00400eb0 ddw  40h
            00400eb4 ddw  198h
            00400eb8 ddw  198h
            00400ebc ddw  198h
            00400ec0 ddw  7Ch
            00400ec4 ddw  198h
            00400ec8 ddw  198h
            00400ecc ddw  198h
            00400ed0 ddw  11Ch
            00400ed4 ddw  198h
            00400ed8 ddw  198h
            00400edc ddw  198h
            00400ee0 ddw  178h
            00400ee4 ddw  198h
            00400ee8 ddw  198h
            00400eec ddw  198h
            00400ef0 ddw  B8h
            00400ef4 ddw  198h
            00400ef8 ddw  198h
            00400efc ddw  198h
            00400f00 ddw  10h
            00400f04 ddw  198h
            00400f08 ddw  198h
            00400f0c ddw  198h
            00400f10 ddw  148h

### exploitation: Solution (command 3)

Loading file into Ghidra allows us to get the general sense of the ARM assembly. From the strings 'Correct' and 'Incorrect' we can trace our way back to the at address 00400c40 where we can locate the following code: Where we load the address of 0x400a3c to x8. Next we load an offset by x11 value from x10 to x9. We add the two together and we jump there. If we check the values defined at sth_interesting we can see the following: The 198h are a bit mysterious, but if we navigate to the address of

Documented artifact:
undefined FUN_0040090c()
0040090c sub          sp,sp,#0x10
00400910 str          x30,[sp, #local_8]
00400914 ldr          x30,[sp, #local_8]
00400918 add          sp,sp,#0x10
0040091c sub          sp,sp,#0x10
00400920 str          w0,[sp, #local_8+0x4]
00400924 ldr          w8,[sp, #local_8+0x4]
00400928 mov          w9,#0x4553
0040092c movk         w9,#0x4343, LSL #16
00400930 subs         w8,w8,w9
00400934 cset         w8,eq
...

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/re_jump.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_jump.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
