# Lament of the Seraph Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3AEB91D8514289E`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/lament_of_the_seraph/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/lament_of_the_seraph/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

This is a pretty self-explanatory function. The function returns 1 if the binary is being debugged which in turn results in the binary being exited.

## Concept

Lets look at the disassembly of the shellcode stored in unk_40A020, Interesting, a retf instruction. This part of the challenge requires further research by the player on the retf or far return instruction and the cs (code segment) register. When executing a far return (retf), the processor pops the return instruction pointer (IP) from the top of the stack into the ip register, and then pops the segment selector (CS) from the top of the stack into the cs register, effecting the mode switch. From our disassembly, we can see that the cs register holds the value 0x33 (after the arithmetic operations).

## Objective

Reproduce the documented solution for Lament of the Seraph Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 64bit Analysis
- 64bit Analysis (command 2)
- 64bit Analysis (command 3)

## Tools

python, strings, file, openssl

## Phases

### analysis: 64bit Analysis

To analyse the shellcode, we need to save it in a different file and open it in 64 bit mode in IDA. In the shellcode, we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size. here is the disassembly after the 32 bytes: Following is the annotated shellcode for better clarity: After this there is the main transformation of the encrypted data: after which the registers get popped and the cs register gets modified to return back to 32 bit mod

```asm
seg000:0000000000000020                 push    rbx
seg000:0000000000000021                 push    rsi
seg000:0000000000000022                 push    rdi
seg000:0000000000000023                 mov     r8, 0AAAAAAAAAAAAAAAAh
seg000:000000000000002D                 mov     rcx, 19h
seg000:0000000000000034                 mov     r9, 0BBBBBBBBBBBBBBBBh
seg000:000000000000003E                 mov     rdi, 20h ; ' '
seg000:0000000000000045                 mov     r10, 0CCCCCCCCCCCCCCCCh
seg000:000000000000004F                 xor     rbx, rbx
seg000:0000000000000052
seg000:0000000000000052 loc_52:                                 ; CODE XREF: seg000:0000000000000075↓j
seg000:0000000000000052                 cmp     rbx, rdi
seg000:0000000000000055                 jnb     short loc_77
seg000:0000000000000057                 mov     al, [r9+rbx]
seg000:000000000000005B                 mov     rax, rbx
seg000:000000000000005E                 xor     rdx, rdx
seg000:0000000000000061                 div     rcx
seg000:0000000000000064                 mov     dl, [r8+rdx]
seg000:0000000000000068                 mov     al, [r9+rbx]
seg000:000000000000006C                 xor     al, dl
seg000:000000000000006E                 mov     [r10+rbx], al
seg000:0000000000000072                 inc     rbx
seg000:0000000000000075                 jmp     short loc_52
seg000:0000000000000077 ; ---------------------------------------------------------------------------
seg000:0000000000000077
seg000:0000000000000077 loc_77:                                 ; CODE XREF: seg000:0000000000000055↑j
seg000:0000000000000077                 pop     rdi
seg000:0000000000000078                 pop     rsi
seg000:0000000000000079                 pop     rbx
seg000:000000000000007A                 push    2
seg000:000000000000007C                 pop     rax
seg000:000000000000007D                 shl     eax, 4
seg000:0000000000000080                 add     al, 3
seg000:0000000000000082                 push    rax
seg000:0000000000000083                 push    0
seg000:0000000000000088                 retfq
```

**Expected:** we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size.

### analysis: 64bit Analysis (command 2)

To analyse the shellcode, we need to save it in a different file and open it in 64 bit mode in IDA. In the shellcode, we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size. here is the disassembly after the 32 bytes: Following is the annotated shellcode for better clarity: After this there is the main transformation of the encrypted data: after which the registers get popped and the cs register gets modified to return back to 32 bit mod

```asm
mov r8, 0xAAAAAAAAAAAAAAAAh   ; xor_key pointer
mov rcx, 19h                  ; key_len
mov r9, 0xBBBBBBBBBBBBBBBBh   ; encrypted_data pointer
mov rdi, 20h                  ; encrypted_data size (32 bytes)
mov r10, 0xCCCCCCCCCCCCCCCCh  ; output buffer pointer
xor rbx, rbx                  ; counter = 0
```

**Expected:** we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size.

### analysis: 64bit Analysis (command 3)

To analyse the shellcode, we need to save it in a different file and open it in 64 bit mode in IDA. In the shellcode, we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size. here is the disassembly after the 32 bytes: Following is the annotated shellcode for better clarity: After this there is the main transformation of the encrypted data: after which the registers get popped and the cs register gets modified to return back to 32 bit mod

```asm
xor_loop:
    cmp rbx, rdi              ; if (counter >= 32)
    jnb done

    mov al, [r9+rbx]          ; encrypted_byte = encrypted_data[counter]
    mov rax, rbx
    xor rdx, rdx
    div rcx                   ; rax = counter / key_len, rdx = counter % key_len

    mov dl, [r8+rdx]          ; key_byte = xor_key[counter % key_len]
    mov al, [r9+rbx]
    xor al, dl                ; decrypted = encrypted ^ key_byte
    mov [r10+rbx], al         ; output[counter] = decrypted

    inc rbx                   ; counter++
    jmp xor_loop
```

**Expected:** we see the function prologue after 32 bytes, and it also so happens that the AES key required is of 32 bytes size.

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/lament_of_the_seraph/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/lament_of_the_seraph/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
