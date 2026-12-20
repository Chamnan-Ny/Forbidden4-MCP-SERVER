# assembly-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39DEFE060D073A19`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/assembly-2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/assembly-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

What does asm2(0x7,0x28) return? Submit the flag as a hexadecimal value (starting with '0x').

## Concept

What does asm2(0x7,0x28) return? Submit the flag as a hexadecimal value (starting with '0x').

## Objective

Reproduce the documented solution for assembly-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python

## Phases

### analysis: Description:

What does asm2(0x7,0x28) return? Submit the flag as a hexadecimal value (starting with '0x').

Documented artifact:
.intel_syntax noprefix
.bits 32
	
.global asm2

asm2:
	push   	ebp
	mov    	ebp,esp
	sub    	esp,0x10
	mov    	eax,DWORD PTR [ebp+0xc]
	mov 	DWORD PTR [ebp-0x4],eax
	mov    	eax,DWORD PTR [ebp+0x8]
	mov	DWORD PTR [ebp-0x8],eax
	jmp    	part_b
part_a:	
	add    	DWORD PTR [ebp-0x4],0x1
	add	DWORD PTR [ebp+0x8],0x76
part_b:	
	cmp    	DWORD PTR [ebp+0x8],0xa1de
	jle    	part_a
	mov    	eax,DWORD PTR [ebp-0x4]
	mov	esp,ebp
	pop	ebp
	ret

**Expected:** return? Submit the flag as a hexadecimal value (starting with '0x').

### exploitation: Solution:

This is how the stack looks like after performing the sub esp,0x10 command: What happens later is: We jump to part_b: Jumping to part_a: We then execute part_b again, comparing local2 and 0xa1de. We do this until local2 > 0xa1de, then return local1. In python, this is equal to: So the flag is 392 = 0x188.

Documented artifact:
+---------+
|         | <-- ebp - 0x10 (local4)
+---------+
|         | <-- ebp - 0xc (local3)
+---------+
|         | <-- ebp - 0x8 (local2)
+---------+
|         | <-- ebp - 0x4 (local1)
+---------+
| old ebp | <-- ebp
+---------+
| ret     | <-- ebp + 0x4
+---------+
| 0x7     | <-- ebp + 0x8 (arg1)
+---------+
| 0x28    | <-- ebp + 0xc (arg2)
+---------+

**Expected:** return local1.

### exploitation: Solution: (command 2)

This is how the stack looks like after performing the sub esp,0x10 command: What happens later is: We jump to part_b: Jumping to part_a: We then execute part_b again, comparing local2 and 0xa1de. We do this until local2 > 0xa1de, then return local1. In python, this is equal to: So the flag is 392 = 0x188.

Documented artifact:
mov    	eax,DWORD PTR [ebp+0xc]	; eax = 0x28
	mov 	DWORD PTR [ebp-0x4],eax ; local1 = 0x28
	mov    	eax,DWORD PTR [ebp+0x8] ; eax = 0x7
	mov	    DWORD PTR [ebp-0x8],eax	; local2 = 0x7
	jmp    	part_b

**Expected:** return local1.

### exploitation: Solution: (command 3)

This is how the stack looks like after performing the sub esp,0x10 command: What happens later is: We jump to part_b: Jumping to part_a: We then execute part_b again, comparing local2 and 0xa1de. We do this until local2 > 0xa1de, then return local1. In python, this is equal to: So the flag is 392 = 0x188.

Documented artifact:
part_b:	
	cmp    	DWORD PTR [ebp+0x8],0xa1de  ; compare local2 and 0xa1de
	jle    	part_a						; Jump to part_a, since 0x7 <= 0xa1de
	mov    	eax,DWORD PTR [ebp-0x4]

**Expected:** return local1.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/assembly-2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/assembly-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
