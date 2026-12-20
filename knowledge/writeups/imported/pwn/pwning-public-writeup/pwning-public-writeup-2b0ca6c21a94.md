# tinyvm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEA141C1E59D7550`
> Repository: pwning/public-writeup
> Original path: rwctf2023/pwn_tinyvm/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/pwn_tinyvm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

The goal of TinyVM is to be small, so there is likely not a lot of code ensuring memory safety. The code is quick to download and compile, and it has a few example programs that show its functionality, making it pretty straightforward to get started.

## Concept

Looking at the different operations in tvm_step, nothing else really jumped out as immediately vulnerable. My next thought was to look at the mem variable to see if there were any other chances to access memory from this region. The mem object looks like: The mem_space pointer seemed interesting, and besides being used to set ebp/esp, it is only used in the tvm_parse_args function. Reading into this code a bit, it handles situations where the argument is a memory address in brackets, such as [0]. However, it only handles situations where the inner text is a value, not a register. This led me to try some more testing, where I triggered a crash. After some testing I figured out the base addres

## Objective

Reproduce the documented solution for tinyvm and recover the flag.

## Prerequisites

- The initial vulnerability I found seemed a little useless with the new primitive; however, I did rely on it to leak strings from the binary since I could read several addresses in one program. This was important for me to be able to recover the correct libc to use. Here is the program for that: This found GNU C Library (Ubuntu GLIBC 2.35-0ubuntu3.1) which I downloaded here.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerabilities
- Vulnerabilities (command 2)
- Vulnerabilities (command 3)
- Second Vulnerability

## Tools

netcat, strings

## Phases

### analysis: Vulnerabilities

As an initial test, I just wanted to see what would happen after several pop operations. It looks like the crash is at a page boundary, which makes a lot of sense, so we look at the memory map to get a better picture of what happened. There are a couple interesting things to note here: 1. When I change the loop to use push ops instead, we crash with a write operation at the lower boundary of the page mapping, just below libc in memory, so this is probably our VM's memory space 2. It is mapped di

Documented artifact:
static inline void tvm_step(struct tvm_ctx *vm, int *instr_idx)
{
	int **args = vm->prog->args[*instr_idx];

	switch (vm->prog->instr[*instr_idx]) {
/* nop   */	case 0x0:  break;
/* int   */	case 0x1:  /* unimplemented */ break;
/* mov   */	case 0x2:  *args[0] = *args[1]; break;
/* push  */	case 0x3:  tvm_stack_push(vm->mem, args[0]); break;
/* pop   */	case 0x4:  tvm_stack_pop(vm->mem, args[0]); break;
/* pushf */	case 0x5:  tvm_stack_push(vm->mem, &vm->mem->FLAGS); break;
/* popf  */	case 0x6:  tvm_stack_pop(vm->mem, args[0]); break;
/* inc   */	case 0x7:  ++(*args[0]); break;
...

**Expected:** start:
    pop eax
    jmp start

### analysis: Vulnerabilities (command 2)

As an initial test, I just wanted to see what would happen after several pop operations. It looks like the crash is at a page boundary, which makes a lot of sense, so we look at the memory map to get a better picture of what happened. There are a couple interesting things to note here: 1. When I change the loop to use push ops instead, we crash with a write operation at the lower boundary of the page mapping, just below libc in memory, so this is probably our VM's memory space 2. It is mapped di

Documented artifact:
static inline void tvm_stack_push(struct tvm_mem *mem, int *item)
{
	mem->registers[0x6].i32_ptr -= 1;
	*mem->registers[0x6].i32_ptr = *item;
}

static inline void tvm_stack_pop(struct tvm_mem *mem, int *dest)
{
	*dest = *mem->registers[0x6].i32_ptr;
	mem->registers[0x6].i32_ptr += 1;
}

**Expected:** start:
    pop eax
    jmp start

### analysis: Vulnerabilities (command 3)

As an initial test, I just wanted to see what would happen after several pop operations. It looks like the crash is at a page boundary, which makes a lot of sense, so we look at the memory map to get a better picture of what happened. There are a couple interesting things to note here: 1. When I change the loop to use push ops instead, we crash with a write operation at the lower boundary of the page mapping, just below libc in memory, so this is probably our VM's memory space 2. It is mapped di

Documented artifact:
union tvm_reg_u {
	int32_t i32;
	int32_t *i32_ptr;

	union {
		int16_t h;
		int16_t l;
	} i16;

};

**Expected:** start:
    pop eax
    jmp start

### analysis: Second Vulnerability

Looking at the different operations in tvm_step, nothing else really jumped out as immediately vulnerable. My next thought was to look at the mem variable to see if there were any other chances to access memory from this region. The mem object looks like: The mem_space pointer seemed interesting, and besides being used to set ebp/esp, it is only used in the tvm_parse_args function. Reading into this code a bit, it handles situations where the argument is a memory address in brackets, such as [0]

Documented artifact:
struct tvm_mem {
	/*
	 *	Similar to x86 FLAGS register
	 *
	 *	0x1	EQUAL
	 *	0x2	GREATER
	 *
	 */

	int FLAGS;
	int remainder;

	void *mem_space;
	int mem_space_size;

	union tvm_reg_u *registers;
};

**Expected:** start:
    mov eax, [-0x20]

### analysis: Second Vulnerability (command 2)

Looking at the different operations in tvm_step, nothing else really jumped out as immediately vulnerable. My next thought was to look at the mem variable to see if there were any other chances to access memory from this region. The mem object looks like: The mem_space pointer seemed interesting, and besides being used to set ebp/esp, it is only used in the tvm_parse_args function. Reading into this code a bit, it handles situations where the argument is a memory address in brackets, such as [0]

Documented artifact:
...
		/* Check to see whether the token specifies an address */
		if (instr_tokens[*instr_place+1 + i][0] == '[') {
			char *end_symbol = strchr(
				instr_tokens[*instr_place+1 + i], ']');

			if (end_symbol) {
				*end_symbol = 0;
				args[i] = &((int *)vm->mem->mem_space)[
					tvm_parse_value(instr_tokens[
						*instr_place+1 + i] + 1)];

				continue;
			}
		}
...

**Expected:** start:
    mov eax, [-0x20]

### analysis: Fixing the Environment

The initial vulnerability I found seemed a little useless with the new primitive; however, I did rely on it to leak strings from the binary since I could read several addresses in one program. This was important for me to be able to recover the correct libc to use. Here is the program for that: This found GNU C Library (Ubuntu GLIBC 2.35-0ubuntu3.1) which I downloaded here.

Documented artifact:
start:
    mov eax, 0
	mov ecx, 10

loop0:
    pop eax
    cmp eax, 0x20554e47 # GNU
	jne loop0

    # prn eax

loop1:
    pop eax
    prn eax
    dec ecx
    cmp ecx, 0
	jne loop1

# loop2:
#     je loop2

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/pwn_tinyvm/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/pwn_tinyvm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
