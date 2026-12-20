# ARMssembly 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D16877E026A0631`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: ARMssembly-2/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

If you've read my previous ARMssembly writeups, you know the drill. It's time to delv deep into the functions.

## Concept

If you've read my previous ARMssembly writeups, you know the drill. It's time to delv deep into the functions.

## Objective

Reproduce the documented solution for ARMssembly 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Function analysis
- Solving it

## Tools

file, radare2

## Phases

### analysis: Function analysis

If you've read my previous ARMssembly writeups, you know the drill. It's time to delv deep into the functions.

Documented artifact:
func1:
	sub	sp, sp, #32
	str	w0, [sp, 12]  
	str	wzr, [sp, 24] 
	str	wzr, [sp, 28] 
	b	.L2
.L3: 
+-->ldr	w0, [sp, 24]           
|	add	w0, w0, 3               
|	str	w0, [sp, 24]           
|	ldr	w0, [sp, 28]           
|	add	w0, w0, 1              
|	str	w0, [sp, 28]           
.L2:                           
|	ldr	w1, [sp, 28]            
|	ldr	w0, [sp, 12]            
|	cmp	w1, w0                  
+---bcc	.L3          
	ldr	w0, [sp, 24] 
	add	sp, sp, 32
	ret
	.size	func1, .-func1
	.section	.rodata
	.align	3

### analysis: Solving it

So what do we actually need to do? Well think about it... we just want to loop. But can we do this without looping? 2403814618 loops is quite a lot.... How about we just calculate 2403814618 * 3, since we know that 3 will be added everytime and this is what will be printed. What is the result? 7211443854 Great! Just turn into hex and... Well not so fast. It needs to be a 32bit number, here's how we convert:

```py
>>> result = int(hex(7211443854),16) & 0xffffffff
>>> f'{result:08x}'
'add5e68e'
>>>
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `ARMssembly-2/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/ARMssembly-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
