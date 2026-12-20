# Google CTF 2023 - RE: Auxin writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4D1EF1A95A1681F`
> Repository: google/google-ctf
> Original path: 2023/quals/rev-auxin/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-auxin/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Google CTF 2023 - RE: Auxin writeup.

## Concept

Public 2023 write-up for Google CTF 2023 - RE: Auxin writeup.

## Objective

Reproduce the documented solution for Google CTF 2023 - RE: Auxin writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, git, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
|04e6   #00             ( 8000 )
|04e8   SWP             ( 04 )
|04e9   #084e           ( a0084e )
|04ec   ADD2            ( 38 )
|04ed   LDA             ( 14 )
|04ee   #00             ( 8000 )
|04f0   LDZ2            ( 30 )
|04f1   #04             ( 8004 )
|04f3   SFT2            ( 3f )
|04f4   #42             ( 8042 )
|04f6   LDZ             ( 10 )
|04f7   #00             ( 8000 )
|04f9   SWP             ( 04 )
|04fa   SUB2            ( 39 )
|04fb   #0003           ( a00003 )
|04fe   DIV2k           ( bb )
|04ff   MUL2            ( 3a )
|0500   SUB2            ( 39 )
|0501   NIP             ( 03 )
|0502   #05             ( 8005 )
|0504   MUL             ( 1a )

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
|0100	#0131		( a00131 )
|0103	#06		( 8006 )
|0105	DEO2		( 37 )
|0106	#000b		( a0000b )
|0109	#08		( 8008 )
|010b	DEO2		( 37 )
|010c	#15bf		( a015bf )
|010f	#0a		( 800a )
|0111	DEO2		( 37 )
|0112	#38bf		( a038bf )
|0115	#0c		( 800c )
|0117	DEO2		( 37 )
|0118	#0149		( a00149 )
|011b	#20		( 8020 )
|011d	DEO2		( 37 )
|011e	#052a		( a0052a )
|0121	#80		( 8080 )
|0123	DEO2		( 37 )
|0124	#0200		( a00200 )
|0127	#22		( 8022 )
|0129	DEO2		( 37 )
|012a	#0140		( a00140 )
|012d	#24		( 8024 )
|012f	DEO2		( 37 )
|0130	BRK		( 00 )

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
System.metadata = 0x131
System.red = 0x000b
System.green = 0x15bf
System.blue = 0x38bf

Screen.vector = 0x0149
Screen.width = 0x0200
Screen.height = 0x0140

Controller.vector = 0x052a

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
; 52a: the controller isr
; if [3] > 1 return ; probably [3] is state, good/bad/unchecked
; [3] = 0
; if key == 0x08 goto 571 ; backspace
; if key == 0x0d goto 590 ; newline
; if key  0x7e return
; if [2] > 0x7f return ; [2] is current flag length, max 7f
; [[2] + 0x80] = key ; so flag is stored at 0x80:0xff
; [2]++
; return
; 571: ; backspace
; if [2] == 0 return
; [2]--
; [[2]+0x80] = 0
; return

; 590: ; after newline, check flag
; [3] = 3
; call 78d1
; return

; 78d1:
; [5c7] = 78ea (start from this address)
; [5cb] = 7942 ; end on this address
; [5d4] = da49 ; this is encryption key
; call 5c6
; 78ea: ; start of encrypted code

; 5c6: (decrypt data function)
; if 0 == 0: goto 5f4 ; will be overwritten
; some encryption on the return address? xors, shifts etc.
; let's not reverse this, just dump from emulator
; jump 5c9
; 5f4:
; return

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
2 7 7   22 151 3 
   7  5    3   6 
37 7  2  22  2 72
     4 6     4   
 4  4   5 5      
3    2 12   42   
 9  32 9 3   2 73
 1  4     6    4 
 7 5  6  1 1 8 4 
2 2 1  1  1723 34
 5254446  2   1  
2      2 3   2 5 
  56  99     4 5 
  3   8   7 16 32
4 4 5  2  3 4  3 
 4  4  2 162 1 1 
  6 7 5 93 1  7  
 5   12     4 7 8
1 773       7

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** if [7bea] > 10 return ; if component size > 10
if 6f6[ii]&f0 return ; maybe it’s a wall?
if 6f6[ii] != [7be9] return ; if current tile color is wrong
6f6[ii] |= 0x10 ; visited
[7bea]++ ; size++
if ii % 0x11 != 0
	dfs(ii-1)
if ii % 0x11 != 0x10:
	dfs(ii+1)
if ii/0x11 != 0
	dfs(ii-0x11)
if ii/0x11 != 0x12
	dfs(ii+0x11)

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/rev-auxin/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-auxin/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
