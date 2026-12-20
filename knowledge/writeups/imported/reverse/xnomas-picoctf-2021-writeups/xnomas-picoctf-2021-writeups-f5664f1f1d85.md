# ARMssembly 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5F621B8BA24118A`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: ARMssembly-1/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.

## Concept

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.

## Objective

Reproduce the documented solution for ARMssembly 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Going through the functions
- Going through the functions (command 2)
- Going through the functions (command 3)
- Solving

## Tools

file

## Phases

### analysis: Going through the functions

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.

Documented artifact:
func:
	sub	sp, sp, #32
	str	w0, [sp, 12] 
	mov	w0, 68
	str	w0, [sp, 16] 
	mov	w0, 2
	str	w0, [sp, 20] 
	mov	w0, 3
	str	w0, [sp, 24] 
	ldr	w0, [sp, 20] 
	ldr	w1, [sp, 16] 
	lsl	w0, w1, w0   
	str	w0, [sp, 28] 
	ldr	w1, [sp, 28] 
	ldr	w0, [sp, 24] 
	sdiv	w0, w1, w0 
	str	w0, [sp, 28] 
	ldr	w1, [sp, 28] 
	ldr	w0, [sp, 12] 
	sub	w0, w1, w0   
	str	w0, [sp, 28] 
	ldr	w0, [sp, 28] 
	add	sp, sp, 32
	ret
	.size	func, .-func
	.section	.rodata
	.align	3

**Expected:** mov w0, 68
...
lsl x,y,z
...
sdiv x,y,z

### analysis: Going through the functions (command 2)

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.

Documented artifact:
sub	sp, sp, #32
	str	w0, [sp, 12] 
	mov	w0, 68
	str	w0, [sp, 16] 
	mov	w0, 2
	str	w0, [sp, 20] 
	mov	w0, 3
	str	w0, [sp, 24]

**Expected:** mov w0, 68
...
lsl x,y,z
...
sdiv x,y,z

### analysis: Going through the functions (command 3)

Yet again we have a chall_1.S arm assembly file, so time to look at the functions and go through it.

Documented artifact:
stack + 12 = user input
stack + 16 = 68
stack + 20 = 2
stack + 24 = 3

**Expected:** mov w0, 68
...
lsl x,y,z
...
sdiv x,y,z

### analysis: Solving

So what is the important part? Where does our input come into play?

Documented artifact:
<REDACTED_FLAG>

**Expected:** sub	w0, w1, w0

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `ARMssembly-1/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
