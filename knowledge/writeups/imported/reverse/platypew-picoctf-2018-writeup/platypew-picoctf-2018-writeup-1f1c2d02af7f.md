# assembly-0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7322A327944851F`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Reversing/assembly-0/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/assembly-0/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What does asm0(0xc9,0xb0) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. Source located in the directory at /problems/assembly-0_4_0f197369bfc00a9211504cf65ac31994.

## Concept

What does asm0(0xc9,0xb0) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. Source located in the directory at /problems/assembly-0_4_0f197369bfc00a9211504cf65ac31994.

## Objective

Reproduce the documented solution for assembly-0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

In assembly, the return value is always _eax_ _eax_ has value _0xc9_ and _ebx_ has value _0xb0_. As the value of _eax_ is replaced with _ebx_ when mov eax,ebx is executed, the returned value is _0xb0_.

```asm
asm0:
	push	ebp
	mov	ebp,esp
	mov	eax,DWORD PTR [ebp+0x8]
	mov	ebx,DWORD PTR [ebp+0xc]
	mov	eax,ebx
	mov	esp,ebp
	pop	ebp	
	ret
```

**Expected:** return value is always _eax_ _eax_ has value _0xc9_ and _ebx_ has value _0xb0_.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Reversing/assembly-0/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/assembly-0/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
