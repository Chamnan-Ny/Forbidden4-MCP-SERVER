# Plaid CTF 2014: paris

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44B8EB32329AE83F`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/paris/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/paris/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

The binary is a password crackme. It uses a VM with 20 different opcodes for obfuscating the password checking algorithm. The VM does some peculiar things however. We need to find a password such that ESI has the value 0xdeadbeef after process_password gets called: Looking at process_password each attempt to decode a VM instruction also generates an exception: It seems the SEH handler is actually responsible for decoding the instructions. Also, note the sub edi, 1111h which will be important later. Looking at the SEH handler: It doesn’t seem to do anything too special. It just loops through an array of functions for each exception that gets generated. Looking at the function array: Looking a

## Concept

The binary is a password crackme. It uses a VM with 20 different opcodes for obfuscating the password checking algorithm. The VM does some peculiar things however. We need to find a password such that ESI has the value 0xdeadbeef after process_password gets called: Looking at process_password each attempt to decode a VM instruction also generates an exception: It seems the SEH handler is actually responsible for decoding the instructions. Also, note the sub edi, 1111h which will be important later. Looking at the SEH handler: It doesn’t seem to do anything too special. It just loops through an array of functions for each exception that gets generated. Looking at the function array: Looking a

## Objective

Reproduce the documented solution for Plaid CTF 2014: paris and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, radare2

## Phases

### analysis: Write-up

The binary is a password crackme. It uses a VM with 20 different opcodes for obfuscating the password checking algorithm. The VM does some peculiar things however. We need to find a password such that ESI has the value 0xdeadbeef after process_password gets called: Looking at process_password each attempt to decode a VM instruction also generates an exception: It seems the SEH handler is actually responsible for decoding the instructions. Also, note the sub edi, 1111h which will be important lat

```nasm
.text:00401056 call    process_password
.text:0040105B push    0FFFFFFF5h                      ; nStdHandle
.text:0040105D call    ds:GetStdHandle
.text:00401063 push    0
.text:00401065 push    offset NumberOfCharsWritten
.text:0040106A cmp     esi, 0DEADBEEFh
.text:00401070 jnz     try_again
```

**Expected:** [0000] nop
[0001] nop
[0002] nop
[0003] mov r2, 0x3133
[0006] mov r3, 0x0
[0009] mov r4, 0xff00
[000c] mov r5, 0xff
loop_mem:
  [000f] mov r0, word [r3]    ;; actually r0 = [r3] - 3332h, because of sub edi, 1111h and the loopy behavior
  [0011] mov r7, r0
  [0013] bswap r7
  [0014] not r7
  [0015] cmp r7, r2
  [0017] jz loop_mem_exit
  [001a] mov r6, r7
  [001c] and r6, r4
  ;; r7 = word[r3] & 0xff
  [001e] and r7, r5
  ;; r6 = word[r3] & 0xff00 >> 8
  [0020] shr r6, 8
  [0021] xor r7, r6
  ;; r6 = 0x200
  [0023] mov r6, 0x200
  [0026] add r7, r7
  [0028] add r6, r7
  [002a] mov r7, word [r6]
  [002c] bswap r7
  [002d] pop r6
  [002e] xor r7, r6
  [0030] push r6
  [0031] push r7
  [0032] xor200h r3
  [0033] inc r3
[0034] jmp loop_mem
loop_mem_exit:
;; r7 = 0
;; r2 = 0x100
;; r6 = 0xaf21
[0037] xor r7, r7
[0039] mov r2, 0x100
[003c] mov r6, 0xaf21
loop_stack:
  [003f] mov r5, word [r2]
  [0041] bswap r5
  [0042] inc r2
  [0043] inc r2
  [0044] pop r3    ;; need to pop 0x5a4d here before

### analysis: Write-up (command 2)

The binary is a password crackme. It uses a VM with 20 different opcodes for obfuscating the password checking algorithm. The VM does some peculiar things however. We need to find a password such that ESI has the value 0xdeadbeef after process_password gets called: Looking at process_password each attempt to decode a VM instruction also generates an exception: It seems the SEH handler is actually responsible for decoding the instructions. Also, note the sub edi, 1111h which will be important lat

```nasm
.text:00402066 process_password proc near
.text:00402066 xor     ecx, ecx
.text:00402068
.text:00402068 loop_vm:
.text:00402068 push    offset seh_handler
.text:0040206D push    large dword ptr fs:0
.text:00402074 mov     large fs:0, esp
.text:0040207B mov     eax, 0
.text:00402080 mov     [eax], eax                      ; jump to seh_handler
.text:00402082 sub     edi, 1111h                      ; also important
.text:00402088 pop     large dword ptr fs:0
.text:0040208F add     esp, 4
.text:00402092 cmp     vm_done_flag, 1
.text:00402099 jz      vm_done
.text:0040209F jmp     short loop_vm
.text:0040209F process_password endp
```

**Expected:** [0000] nop
[0001] nop
[0002] nop
[0003] mov r2, 0x3133
[0006] mov r3, 0x0
[0009] mov r4, 0xff00
[000c] mov r5, 0xff
loop_mem:
  [000f] mov r0, word [r3]    ;; actually r0 = [r3] - 3332h, because of sub edi, 1111h and the loopy behavior
  [0011] mov r7, r0
  [0013] bswap r7
  [0014] not r7
  [0015] cmp r7, r2
  [0017] jz loop_mem_exit
  [001a] mov r6, r7
  [001c] and r6, r4
  ;; r7 = word[r3] & 0xff
  [001e] and r7, r5
  ;; r6 = word[r3] & 0xff00 >> 8
  [0020] shr r6, 8
  [0021] xor r7, r6
  ;; r6 = 0x200
  [0023] mov r6, 0x200
  [0026] add r7, r7
  [0028] add r6, r7
  [002a] mov r7, word [r6]
  [002c] bswap r7
  [002d] pop r6
  [002e] xor r7, r6
  [0030] push r6
  [0031] push r7
  [0032] xor200h r3
  [0033] inc r3
[0034] jmp loop_mem
loop_mem_exit:
;; r7 = 0
;; r2 = 0x100
;; r6 = 0xaf21
[0037] xor r7, r7
[0039] mov r2, 0x100
[003c] mov r6, 0xaf21
loop_stack:
  [003f] mov r5, word [r2]
  [0041] bswap r5
  [0042] inc r2
  [0043] inc r2
  [0044] pop r3    ;; need to pop 0x5a4d here before

### analysis: Write-up (command 3)

The binary is a password crackme. It uses a VM with 20 different opcodes for obfuscating the password checking algorithm. The VM does some peculiar things however. We need to find a password such that ESI has the value 0xdeadbeef after process_password gets called: Looking at process_password each attempt to decode a VM instruction also generates an exception: It seems the SEH handler is actually responsible for decoding the instructions. Also, note the sub edi, 1111h which will be important lat

```nasm
.text:00402376 seh_handler:
.text:00402376 movzx   eax, byte ptr vm_current_opcode_dispatch
.text:0040237D add     eax, offset vm_opcode_dispatch
.text:00402382 mov     eax, [eax]
.text:00402384 add     byte ptr vm_current_opcode_dispatch, 4
.text:0040238B cmp     byte ptr vm_current_opcode_dispatch, 50h
.text:00402392 jl      short loc_40239B
.text:00402394 mov     byte ptr vm_current_opcode_dispatch, 0
.text:0040239B
.text:0040239B loc_40239B:
.text:0040239B jmp     eax
```

**Expected:** [0000] nop
[0001] nop
[0002] nop
[0003] mov r2, 0x3133
[0006] mov r3, 0x0
[0009] mov r4, 0xff00
[000c] mov r5, 0xff
loop_mem:
  [000f] mov r0, word [r3]    ;; actually r0 = [r3] - 3332h, because of sub edi, 1111h and the loopy behavior
  [0011] mov r7, r0
  [0013] bswap r7
  [0014] not r7
  [0015] cmp r7, r2
  [0017] jz loop_mem_exit
  [001a] mov r6, r7
  [001c] and r6, r4
  ;; r7 = word[r3] & 0xff
  [001e] and r7, r5
  ;; r6 = word[r3] & 0xff00 >> 8
  [0020] shr r6, 8
  [0021] xor r7, r6
  ;; r6 = 0x200
  [0023] mov r6, 0x200
  [0026] add r7, r7
  [0028] add r6, r7
  [002a] mov r7, word [r6]
  [002c] bswap r7
  [002d] pop r6
  [002e] xor r7, r6
  [0030] push r6
  [0031] push r7
  [0032] xor200h r3
  [0033] inc r3
[0034] jmp loop_mem
loop_mem_exit:
;; r7 = 0
;; r2 = 0x100
;; r6 = 0xaf21
[0037] xor r7, r7
[0039] mov r2, 0x100
[003c] mov r6, 0xaf21
loop_stack:
  [003f] mov r5, word [r2]
  [0041] bswap r5
  [0042] inc r2
  [0043] inc r2
  [0044] pop r3    ;; need to pop 0x5a4d here before

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/paris/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/paris/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
