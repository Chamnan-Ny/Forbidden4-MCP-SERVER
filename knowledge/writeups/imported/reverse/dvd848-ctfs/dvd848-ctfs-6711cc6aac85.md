# assembly-3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98AB70EC3FB9B86F`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/assembly-3.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/assembly-3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

What does asm3(0xb3fb1998,0xfe1a474d,0xd5373fd4) return? Submit the flag as a hexadecimal value (starting with '0x').

## Concept

What does asm3(0xb3fb1998,0xfe1a474d,0xd5373fd4) return? Submit the flag as a hexadecimal value (starting with '0x').

## Objective

Reproduce the documented solution for assembly-3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Phases

### analysis: Description:

What does asm3(0xb3fb1998,0xfe1a474d,0xd5373fd4) return? Submit the flag as a hexadecimal value (starting with '0x').

Documented artifact:
.intel_syntax noprefix
.bits 32
	
.global asm3

asm3:
	push   	ebp
	mov    	ebp,esp
	mov	eax,0x62
	xor	al,al
	mov	ah,BYTE PTR [ebp+0xa]
	sal	ax,0x10
	sub	al,BYTE PTR [ebp+0xd]
	add	ah,BYTE PTR [ebp+0xe]
	xor	ax,WORD PTR [ebp+0x10]
	mov	esp, ebp
	pop	ebp
	ret

**Expected:** return? Submit the flag as a hexadecimal value (starting with '0x').

### exploitation: Solution:

This is how the stack looks like after performing the mov ebp,esp command: And due to endianness (little-endian), this is how the stack looks like, relative to ebp: What happens later is: So the flag is 0x1ab9 ^ 0x3fd4 = 0x256d.

Documented artifact:
+---------------+
| old ebp       | <-- ebp
+---------------+
| ret           | <-- ebp + 0x4
+---------------+
| 0xb3fb1998    | <-- ebp + 0x8 (arg1)
+---------------+
| 0xfe1a474d    | <-- ebp + 0xc (arg2)
+---------------+
| 0xd5373fd4    | <-- ebp + 0x10 (arg3)
+---------------+

### exploitation: Solution: (command 2)

This is how the stack looks like after performing the mov ebp,esp command: And due to endianness (little-endian), this is how the stack looks like, relative to ebp: What happens later is: So the flag is 0x1ab9 ^ 0x3fd4 = 0x256d.

Documented artifact:
Byte grouping:

+0x8 +0x9 +0xA +0xB +0xC +0xD +0xE +0xF +0x10 0x11 0x12 0x13
+----+----+----+----+----+----+----+----+----+----+----+----+
| 98 | 19 | fb | b3 | 4d | 47 | 1a | fe | d4 | 3f | 37 | d5 |
+----+----+----+----+----+----+----+----+----+----+----+----+

Word grouping:
+0x8   +0xA   +0xC   +0xE   +0x10  +0x12
+------+------+------+------+------+------+
| 1998 | b3fb | 474d | fe1a | 3fd4 | d537 |
+------+------+------+------+------+------+

### exploitation: Solution: (command 3)

This is how the stack looks like after performing the mov ebp,esp command: And due to endianness (little-endian), this is how the stack looks like, relative to ebp: What happens later is: So the flag is 0x1ab9 ^ 0x3fd4 = 0x256d.

Documented artifact:
push   	ebp
	mov    	ebp,esp
	mov	eax,0x62
	xor	al,al                      ; eax = 0
	mov	ah,BYTE PTR [ebp+0xa]      ; ah = 0xfb (ax = 0xfb00)
	sal	ax,0x10                    ; ax = 0
	sub	al,BYTE PTR [ebp+0xd]      ; al = 0 - 0x47 = 0xb9
	add	ah,BYTE PTR [ebp+0xe]      ; ah = 0 + 0x1a => ax = 0x1ab9
	xor	ax,WORD PTR [ebp+0x10]     ; ax ^ 0x3fd4
	mov	esp, ebp
	pop	ebp
	ret

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/assembly-3.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/assembly-3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
