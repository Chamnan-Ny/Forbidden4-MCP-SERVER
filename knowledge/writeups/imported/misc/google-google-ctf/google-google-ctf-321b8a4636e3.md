# Google CTF 2023 - RE: Turtle writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E68F1CCD2BE1249`
> Repository: google/google-ctf
> Original path: 2023/quals/rev-turtle/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-turtle/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Google CTF 2023 - RE: Turtle writeup.

## Concept

Public 2023 write-up for Google CTF 2023 - RE: Turtle writeup.

## Objective

Reproduce the documented solution for Google CTF 2023 - RE: Turtle writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
00:                DROP -83 VALUES                   MOV reg_2, 4                 DROP -4 VALUES 
01:              MOV reg_2, MEM[0]           MOV STACK[-2], reg_2               MOV reg_4, reg_1 
02:                  CMP reg_2, 67               MOV STACK[-3], 0             MOV STACK[], reg_0 
03:               JUMP BY 13 IF !=           MOV reg_2, STACK[-3]               MOV reg_2, reg_5 
04:              MOV reg_2, MEM[1]                  CMP reg_2, 29               MOV reg_5, reg_4 
05:                  CMP reg_2, 84                JUMP BY 13 IF >            MOV STACK[2], reg_5 
06:               JUMP BY 10 IF !=           MOV reg_2, STACK[-3]            MOV STACK[1], reg_2 
07:              MOV reg_2, MEM[2]               MOV reg_5, reg_2            MOV reg_2, MEM[519] 
08:                  CMP reg_2, 70           MOV reg_2, STACK[-2]                 CMP reg_2, 424 
09:                JUMP BY 7 IF !=               ADD reg_5, reg_2                JUMP BY 2 IF != 
10:              MOV reg_2, MEM[3]           MOV reg_2, STACK[-3]                           LOSE 
11:                 CMP reg_2, 123                  MOV reg_4, 65                CMP STACK[1], 0 
12:                JUMP

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** left function:
0-16: check if <REDACTED_FLAG>
for var1 in range(0, 80):
  stack[var1+3] = 0

24:
loop
    check if flag inside is in range 43..122 (check charset)
    39:
    check that each character is unique (using that array above)
54:
call middle function
memCNT = 0
v0 = 43
loop until v0 > 122
    r2 = v0
    r5 = 30
    r0 = 35
    r1 = r2
    call right function
    v0++
win

; this function copies the middle of the flag, permuted using a constant
; permutation, to memory cells 35..64 (30 bytes)
middle function:
for v3 in range(0, 30): # For each char of the flag
    r2 = [v3+65] # table of small constants
    [r2+35] = [v3+4] # copy flag[i] somewhere

; some binsearch
right function:
(called with tgt = r1 = 43..122, buf = r0 = 35 (permuted flag), flaglen = r5 = 30)
(r4 clobbered immediately, r2 too, rest is saved in vx)
; tgt constant

if r2 == 424: lose. # Probably assert no buffer overflow.
if flaglen == 0:
    r2 = [95 + CNT++]
    if r2 == 4: return
    lose.
r2 = flaglen-1
r2 += (r2>>31) # always zero??
r2 >>= 1
newindex = r2 # approx flaglen/2
if tgt < [buf+newindex]:
    r2 = [95 + CNT++]
    if r2 != 1: lose.
    r5 = newindex
    r0 = buf
    r1 = tgt
    call righ

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/rev-turtle/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-turtle/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
