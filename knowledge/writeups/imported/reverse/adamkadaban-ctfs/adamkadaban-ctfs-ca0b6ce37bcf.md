# Proprietary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-210B4D055A8739DC`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/CSAW Red 2020/rev/Proprietary/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/CSAW%20Red%202020/rev/Proprietary/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

Greetings, employee #9458. Please ensure that our DRM software is sufficiently secure. nc rev.red.csaw.io 5004

## Concept

Greetings, employee #9458. Please ensure that our DRM software is sufficiently secure. nc rev.red.csaw.io 5004

## Objective

Reproduce the documented solution for Proprietary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. GDB
- 1. GDB (command 2)
- 2. ltrace

## Tools

netcat, python, gdb, ghidra, ltrace

## Phases

### analysis: 1. GDB

This is the end of the disassembly of the function that checks the password:

<REDACTED_SECRET> artifact:
0x000000000000124d :	xor    edx,eax
   0x000000000000124f :	mov    eax,DWORD PTR [rbp-0x4]
   0x0000000000001252 :	cdqe   
   0x0000000000001254 :	mov    BYTE PTR [rbp+rax*1-0x80],dl
   0x0000000000001258 :	add    DWORD PTR [rbp-0x4],0x1
   0x000000000000125c :	mov    eax,DWORD PTR [rbp-0x4]
   0x000000000000125f :	cmp    eax,0x18
   0x0000000000001262 :	jbe    0x121a 
   0x0000000000001264 :	lea    rdx,[rbp-0x80]
   0x0000000000001268 :	mov    rax,QWORD PTR [rbp-0x88]
   0x000000000000126f :	mov    rsi,rdx
   0x0000000000001272 :	mov    rdi,rax
   0x0000000000001275 :	call   0x1060 
   0x000000000000127a :	test   eax,eax
   0x000000000000127c :	sete   al
   0x000000000000127f :	movzx  eax,al
   0x0000000000001282 :	leave  
   0x0000000000001283 :	ret

### analysis: 1. GDB (command 2)

This is the end of the disassembly of the function that checks the password:

<REDACTED_SECRET> artifact:
b *trademark + 256
run
RandomFillerString
x/s $rsi

### analysis: 2. ltrace

ltrace is a utility that shows us library calls (like strcmp) When we run ltrace ./proprietary and input a random string, it shows us what is being compared and gives us the flag:

Documented artifact:
puts("Welcome to FlagGiver\342\204\242 Enterpri"...Welcome to FlagGiver™ Enterprises' FlagGiver™!

) = 52
puts("Please input the Password\342\204\242 to "...Please input the Password™ to recieve™ a Flag™:

) = 55
fgets(randomFillerString
"randomFillerString\n", 25, 0x7f60335069a0) = 0x7ffecccf0300
strcmp("randomFillerString\n", "mvsvds~l}tvem&xxbcabfai{") = 5
puts("Sorry\342\204\242, that was the Wrong\342\204\242 "...Sorry™, that was the Wrong™ Password™.
) = 45
+++ exited (status 0) +++

**Expected:** shows us library calls (like strcmp) When we run ltrace .

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/CSAW Red 2020/rev/Proprietary/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/CSAW%20Red%202020/rev/Proprietary/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
