# hackthevote

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AD73F1279C7CF0F`
> Repository: jesusgavancho/obsidian
> Original path: writeups/2020/hackthevote/README.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2020/hackthevote/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge, we are given a 32-bit ELF called x96. After disassembling it in IDA, we get the following code at the entry point. The retf instruction at the end pops the IP followed by the CS register. Looking at the preceding instructions, we can see that the value of CS register becomes 0x33 and that of IP becomes 0x804806c which is actually the next instruction in the code. However, IDA fails to identify it as code. After doing some research I came across the fact that when CS is set to 0x33 the instructions are interpreted as 64-bit. You can read more about it here. Another interesting artefact of interpreting the code as 64-bit with IDA thinking it as 32-bit, is that we see a lot o

## Concept

In this challenge, we are given a 32-bit ELF called x96. After disassembling it in IDA, we get the following code at the entry point. The retf instruction at the end pops the IP followed by the CS register. Looking at the preceding instructions, we can see that the value of CS register becomes 0x33 and that of IP becomes 0x804806c which is actually the next instruction in the code. However, IDA fails to identify it as code. After doing some research I came across the fact that when CS is set to 0x33 the instructions are interpreted as 64-bit. You can read more about it here. Another interesting artefact of interpreting the code as 64-bit with IDA thinking it as 32-bit, is that we see a lot o

## Objective

Reproduce the documented solution for hackthevote and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- x96
- x96 (command 2)
- x96 (command 3)

## Tools

python

## Phases

### analysis: x96

In this challenge, we are given a 32-bit ELF called x96. After disassembling it in IDA, we get the following code at the entry point. The retf instruction at the end pops the IP followed by the CS register. Looking at the preceding instructions, we can see that the value of CS register becomes 0x33 and that of IP becomes 0x804806c which is actually the next instruction in the code. However, IDA fails to identify it as code. After doing some research I came across the fact that when CS is set to

```asm
LOAD:08048054 start           proc far
LOAD:08048054                 dec     eax
LOAD:08048055                 mov     ax, cs
LOAD:08048058                 cmp     ax, 23h
LOAD:0804805C                 jnz     loc_80481A5
LOAD:08048062                 push    eax
LOAD:08048063                 or      al, 13h
LOAD:08048065                 push    eax
LOAD:08048066                 push    offset dword_804806C
LOAD:0804806B                 retf
```

**Expected:** we see a lot of dec eax instructions.

### analysis: x96 (command 2)

In this challenge, we are given a 32-bit ELF called x96. After disassembling it in IDA, we get the following code at the entry point. The retf instruction at the end pops the IP followed by the CS register. Looking at the preceding instructions, we can see that the value of CS register becomes 0x33 and that of IP becomes 0x804806c which is actually the next instruction in the code. However, IDA fails to identify it as code. After doing some research I came across the fact that when CS is set to

```asm
64seg:000000000804806C loc_804806C:
64seg:000000000804806C                 mov     rax, 0DF3A0F66090F1B37h
64seg:0000000008048076                 mov     rdi, 0E9F4E2EBE86423CAh
64seg:0000000008048080                 xor     eax, eax
64seg:0000000008048082                 xor     rdi, rdi
64seg:0000000008048085                 mov     rsi, 80481F6h
64seg:000000000804808C                 mov     rdx, 24h
64seg:0000000008048093                 syscall ; LINUX - sys_read
64seg:0000000008048095                 mov     rdx, offset sub_8048175
64seg:000000000804809C                 mov     ecx, 0
64seg:00000000080480A1
64seg:00000000080480A1 loc_80480A1:
64seg:00000000080480A1                 mov     rbx, 358D0150819CF3C4h
64seg:00000000080480AB                 ror     rbx, cl
64seg:00000000080480AE                 cmp     ecx, 24h
64seg:00000000080480B1                 jz      loc_8048154
64seg:00000000080480B7                 mov     al, [ecx+80481F6h]
64seg:00000000080480BE                 xor     al, bl
64seg:00000000080480C0                 mov     r15, 0B8E8AE0F00000000h
64seg:00000000080480CA                 cmp     al, ds:byte_80481C3[ecx]
64seg:00000000080480D1                 jz      short loc_8048115
64seg:00000000080480D3                 push    0
64seg:00000000080480D5                 mov     rax, 2300000000h
64seg:00000000080480DF                 shr     rax, 18h
64seg:00000000080480E3                 mov     dword ptr [rsp+4], 0
64seg:00000000080480EB                 mov     [rsp+7], ah
64seg:00000000080480EF                 mov     dword ptr [rsp], offset unk_80480F8
64seg:00000000080480F6                 retfq
```

**Expected:** we see a lot of dec eax instructions.

### analysis: x96 (command 3)

In this challenge, we are given a 32-bit ELF called x96. After disassembling it in IDA, we get the following code at the entry point. The retf instruction at the end pops the IP followed by the CS register. Looking at the preceding instructions, we can see that the value of CS register becomes 0x33 and that of IP becomes 0x804806c which is actually the next instruction in the code. However, IDA fails to identify it as code. After doing some research I came across the fact that when CS is set to

```asm
_32seg:080480F8 loc_80480F8:
_32seg:080480F8                 dec     eax
_32seg:080480F9                 mov     eax, 0
_32seg:080480FE                 mov     edx, offset loc_80481A5
_32seg:08048103                 inc     ecx
_32seg:08048104                 dec     eax
_32seg:08048105                 mov     eax, 23h
_32seg:0804810A                 push    eax
_32seg:0804810B                 dec     eax
_32seg:0804810C                 or      al, 13h
_32seg:0804810E                 push    eax
_32seg:0804810F                 push    offset loc_80480A1
_32seg:08048114                 retf
_32seg:08048114 _32seg          ends
```

**Expected:** we see a lot of dec eax instructions.

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `writeups/2020/hackthevote/README.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2020/hackthevote/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
