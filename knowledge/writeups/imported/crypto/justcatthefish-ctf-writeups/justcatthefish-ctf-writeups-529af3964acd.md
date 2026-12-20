# packed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CDF49F4B0DF3254`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/re_packed.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_packed.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Packer is one of the most common technique malwares are using. packed.tar.gz 320fa70af76e54f2b6aec55be4663103d199a4a5

## Concept

Packer is one of the most common technique malwares are using. packed.tar.gz 320fa70af76e54f2b6aec55be4663103d199a4a5

## Objective

Reproduce the documented solution for packed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

ghidra

## Phases

### exploitation: Solution

The binary is packed with an UPX and we can unpack it, but there's no flag in the unpacked code. The flag is hidden in the code that's executed after the binary is unpacked. If we load that packed binary into Ghidra and follow the code from the entry point we can reach the following part: What it des it that it load values into RDX and RAX and xors them. That produces that value for the string FLAG: , that later is passed onto the stack and and address to that location is passed to syscall 0x1 t

```asm
0044ede1        MOV          RDX,0x202021585055
0044edeb        MOV          RAX,0x1a66191c13                                                       FLAG
0044edf5        XOR          RAX,RDX
0044edf8        MOV          qword ptr [RSP + 0x0]=>local_30,RAX
0044edfd        PUSH         RSP=>local_38
0044edfe        POP          RSI
0044edff        MOV          EDX,0x1
0044ee04        PUSH         RDX
0044ee05        PUSH         RDX
0044ee06        MOV          EDX,0x6
0044ee0b        POP          RDI
0044ee0c        POP          RAX
0044ee0d        SYSCALL                                                                             sys_write
```

### exploitation: Solution (command 2)

The binary is packed with an UPX and we can unpack it, but there's no flag in the unpacked code. The flag is hidden in the code that's executed after the binary is unpacked. If we load that packed binary into Ghidra and follow the code from the entry point we can reach the following part: What it des it that it load values into RDX and RAX and xors them. That produces that value for the string FLAG: , that later is passed onto the stack and and address to that location is passed to syscall 0x1 t

```asm
0044ee0f        PUSH         RSP=>local_38
0044ee10        POP          RSI
0044ee11        MOV          EDX,0x80
0044ee16        SUB          RSI,RDX
0044ee19        XOR          EDI,EDI
0044ee1b        XOR          EAX,EAX
0044ee1d        SYSCALL                                                                             sys_read
```

### exploitation: Solution (command 3)

The binary is packed with an UPX and we can unpack it, but there's no flag in the unpacked code. The flag is hidden in the code that's executed after the binary is unpacked. If we load that packed binary into Ghidra and follow the code from the entry point we can reach the following part: What it des it that it load values into RDX and RAX and xors them. That produces that value for the string FLAG: , that later is passed onto the stack and and address to that location is passed to syscall 0x1 t

```asm
0044ee1f        CMP          EAX,0x31
0044ee22        JNZ          LAB_0044eec3
0044ee28        MOV          ECX,EAX
0044ee2a        POP          RDX
0044ee2b        POP          RSI
0044ee2c        LEA          RDI=>local_b0,[RSP + -0x90]
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/re_packed.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_packed.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
