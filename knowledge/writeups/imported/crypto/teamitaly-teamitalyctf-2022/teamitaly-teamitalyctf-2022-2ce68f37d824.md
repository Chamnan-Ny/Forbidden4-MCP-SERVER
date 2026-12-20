# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E604377FFE3E342`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: SpeakingWithHands/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpeakingWithHands/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

The flag is saved in the executable, and it's xored with the license. The program iterates for every character of the license and it executes different instructions, according to the character. Here is a map of the actions: x: mov the first char from LICENSE into r9 y: mov the first char from LICENSE into r10 !: mov the first char from LICENSE into r11 a: mov the first char from LICENSE into r12 1: mov the first char from LICENSE into r13 r: mov playground into r9 O: mov playground into r10 l: mov playground into r11 2: mov playground into r12 W: mov playground into r13 S: copy from flag to *r9, r10 bytes b: xor *r10 with license, r11 bytes ?: call malloc, with r9 bytes. The allocated memory

## Concept

The flag is saved in the executable, and it's xored with the license. The program iterates for every character of the license and it executes different instructions, according to the character. Here is a map of the actions: x: mov the first char from LICENSE into r9 y: mov the first char from LICENSE into r10 !: mov the first char from LICENSE into r11 a: mov the first char from LICENSE into r12 1: mov the first char from LICENSE into r13 r: mov playground into r9 O: mov playground into r10 l: mov playground into r11 2: mov playground into r12 W: mov playground into r13 S: copy from flag to *r9, r10 bytes b: xor *r10 with license, r11 bytes ?: call malloc, with r9 bytes. The allocated memory

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The relevant instructions, along with the obfuscator, are placed in a separated memory area. The code gets deobfuscated according to this formula: clear_byte = obfuscated_byte ^ (0x13371337 + offset) where offset is the position of the byte relative to the beginning of the memory area. The deobfuscated assembly code looks like this: The license should be built this way: x\x0f: Set r9 with the flag length ?: call malloc to allocate the memory playground r: set r9 with the address of playground y\

Documented artifact:
L33T_CODE:

; code unpacker
; rsi contains license_ptr
; rdi contains lib_functions
; rdx contains "function" offset
; rcx contains "function" size
push rbp
mov rbp,rsp
push r8
push rdx
push rcx
push rsi
mov rsi, 0 ; flag, jump to code
.encoder:
mov rax, [rbp-16] ; init key
mov rcx, 3
mul rcx
add rax, 0x13371337

mov rcx, [rbp-8] ; move pointer to function
add rcx, [rbp-16]
mov rbx, [rbp-24]
add rbx, rcx ; last address
.loop:
xor [rcx], al ; decode / encode
inc rcx ; increment pointer
add rax, 3 ; update key
cmp rcx, rbx
jl L33T_CODE.loop
cmp rsi, 0
jne L33T_CODE.finish
pop rsi
mov rax, r8
add rax, [rbp-16]
jmp rax

; code repacker
.repacker:
push rax ; save chars to skip
mov rsi, 1 ; flag, jump to finish
jmp L33T_CODE.encoder
.finish:
pop rax
leave
ret

; from license to register
xor r9, r9
mov r9b, byte [rdi + 1]
mov rax, 2
jmp L33T_CODE.repacker

;
xor r10, r10
mov r10b, byte [rdi + 1]
mov rax, 2
jmp L33T_CODE.repacker

;
xor r11, r11
mov r11b, byte [rdi + 1]

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `SpeakingWithHands/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SpeakingWithHands/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
