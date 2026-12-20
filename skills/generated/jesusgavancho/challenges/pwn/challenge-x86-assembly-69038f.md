---
id: challenge-x86-assembly-69038f
name: x86 assembly
description: Consists of 8 bytes. Also, it can be broken down into small segments. For example, RAX (64 bits) → EAX (32 bits) → AX (16 bits) → AH (high 8 bits), AL (low 8 bits).
category: pwn
triggers: [x86 assembly, buffer_overflow, unknown, x86, assembly]
tools: [gdb, objdump, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-f9e808809008
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# x86 assembly

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-f9e808809008.json` (`TECH-0EC0E0EA4C2CE571`)
**Source validation:** `imported`

## When to use

- x86 assembly
- buffer_overflow
- Unknown

## Steps

### 1. Create 32bit Program

To examine 32bit programs or assembly language, you need to prepare a 32bit executable program. First off, create a sample program with C. Then run “gcc” to compile it to the executable file. You can use this for debugging. If you want to convert the C program to assembly, run this command. The above command generates "sample.s". Then compile it to binary object. Finally you need to use a linker to create the actual binary executable file.

```bash
#include 
#include 

int main(void) {
	printf("Hello world");
	return 0;
}
```

### 2. Create 32bit Program (command 2)

To examine 32bit programs or assembly language, you need to prepare a 32bit executable program. First off, create a sample program with C. Then run “gcc” to compile it to the executable file. You can use this for debugging. If you want to convert the C program to assembly, run this command. The above command generates "sample.s". Then compile it to binary object. Finally you need to use a linker to create the actual binary executable file.

```bash
# If needed
sudo apt install libc6-dev-i386

# -m32: 32bit
# -ggdb: generate the debug information for GDB (GNU debugger)
gcc -m32 -gdb -o sample sample.c
```

### 3. Create 32bit Program (command 3)

To examine 32bit programs or assembly language, you need to prepare a 32bit executable program. First off, create a sample program with C. Then run “gcc” to compile it to the executable file. You can use this for debugging. If you want to convert the C program to assembly, run this command. The above command generates "sample.s". Then compile it to binary object. Finally you need to use a linker to create the actual binary executable file.

```bash
chmod 700 sample
gdb sample
```

### 4. Example (AT&T syntax)

It is often used in Linux. First, create "sample.s" To compile it, run the following two commands. Documented artifact: .section .data result: .asciz "The smallest value is " lr: .ascii ".\n" constant: .int 10 constants: .int 5, 8, 17, 44, 50, 52, 60, 65, 70, 77, 80 # array .section .bss .comm answer, 1 .lcomm buffer 1 .section .text .globl _start _start: nop # used for debugging purposes mov_data_to_registers: movl $100, %eax # mov 100 into the EAX register movl $0x50, buffer # mov 0x50 into buffer memory location mov_data_between_memory_and_registers: movl constant, %ecx indirect_addressing: movl constants, %eax # mov constants value into eax movl constants, %edi # mov memory address into edi movl $25, 4(%edi) # mov immediate val 4b after edi ptr movl $1, %edi # load 2nd index constants label movl constants(, %edi, 4), %ebx find_smallest_value: movl constants(, %edi, 4), %eax cmp %ebx, %eax cmovb %eax, %ebx inc %edi cmp $8, %edi jne find_smallest_value addl $0x30, %ebx

### 5. Example (AT&T syntax) (command 2)

It is often used in Linux. First, create "sample.s" To compile it, run the following two commands.

```bash
# assembler
as -32 -o sample.o sample.s
# linker
ld -m elf_i386 -o sample sample.o
```

### 6. Example (Intel syntax)

It is often used in Windows. Create "hello_world.asm". To assemble the program, run the following command. Then the object file will be created. Documented artifact: section .data msg db 'Hello, World!', 0xa ;string to be printed. db means the Define Byte. len equ $ - msg ;length of the string. equ means 'equate'. '$' means the current address. section .text global _start ;linker (ld) _start: mov edx,len ;message length mov ecx,msg ;message to write mov ebx,1 ;file descriptor (stdout) mov eax,4 ;system call number (sys_write) int 0x80 ;call kernel mov eax,1 ;system call number (sys_exit) int 0x80 ;call kernel

### 7. Example (Intel syntax) (command 2)

It is often used in Windows. Create "hello_world.asm". To assemble the program, run the following command. Then the object file will be created.

```bash
# 32-bit
nasm -f elf32 hello_world.asm -o hello_world.o
ld -m elf_i386 hello_world.o -o hello_world

# 64-bit
nasm -f elf64 hello_world.asm -o hello_world.o
ld hello_world.o -o hello_world
```

## Placeholders to review

`GDB`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
