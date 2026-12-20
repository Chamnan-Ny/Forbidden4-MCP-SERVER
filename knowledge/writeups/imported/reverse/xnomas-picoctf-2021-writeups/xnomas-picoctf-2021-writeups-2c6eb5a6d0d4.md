# ARMssembly 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7DCD5691A5DBA91`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: ARMssembly-0/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I would say that I am somewhat comfortable with classic x86 assembly, but I had to learn about ARM for this challenge (which I love! Learning new stuff is more than cool). So we can break down the first function, step by step:

## Concept

I would say that I am somewhat comfortable with classic x86 assembly, but I had to learn about ARM for this challenge (which I love! Learning new stuff is more than cool). So we can break down the first function, step by step:

## Objective

Reproduce the documented solution for ARMssembly 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding the basics

## Tools

file

## Phases

### analysis: Understanding the basics

I would say that I am somewhat comfortable with classic x86 assembly, but I had to learn about ARM for this challenge (which I love! Learning new stuff is more than cool). So we can break down the first function, step by step:

Documented artifact:
func1:
	sub	sp, sp, #16  
	str	w0, [sp, 12]  
	str	w1, [sp, 8]  
	ldr	w1, [sp, 12] 
	ldr	w0, [sp, 8]   
	cmp	w1, w0       
	bls	.L2          
	ldr	w0, [sp, 12] 
	b	.L3

**Expected:** sub x,y, #z
...
str	w0, [sp, 12]  
str	w1, [sp, 8]
...
ldr	w1, [sp, 12] 
ldr	w0, [sp, 8]
...
cmp	w1, w0
...
bls .L2

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `ARMssembly-0/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
