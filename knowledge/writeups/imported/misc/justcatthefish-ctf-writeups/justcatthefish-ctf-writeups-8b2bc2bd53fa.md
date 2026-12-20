# pwn Make ROP Great Again

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FEA6B54DDF6EDB8`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/pwn_Make_ROP_Great_Again.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/pwn_Make_ROP_Great_Again.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Challenge source: checksec output: The challenge clearly contains a visible buffer overflow, but unfortunately, there are no useful pop; ret-type gadgets in the binary, making it difficult to leak the libc address. However, there is a gadget that allows us to write to the memory pointed to by the rbp address: pop rbp; ret gadget is also available: First thing we do is a stack pivot to bss. Then we call gets which internally calls: _IO_getline. We overwrote lower 2B of return address from _IO_getline to call one-gadget. It was possible because stack was in bss section and we controlled address where gets writes to. Such approach needed 1/16 bruteforce on remote. The first step is a stack pivo

## Concept

Challenge source: checksec output: The challenge clearly contains a visible buffer overflow, but unfortunately, there are no useful pop; ret-type gadgets in the binary, making it difficult to leak the libc address. However, there is a gadget that allows us to write to the memory pointed to by the rbp address: pop rbp; ret gadget is also available: First thing we do is a stack pivot to bss. Then we call gets which internally calls: _IO_getline. We overwrote lower 2B of return address from _IO_getline to call one-gadget. It was possible because stack was in bss section and we controlled address where gets writes to. Such approach needed 1/16 bruteforce on remote. The first step is a stack pivo

## Objective

Reproduce the documented solution for pwn Make ROP Great Again and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Make ROP Great Again
- Make ROP Great Again (command 2)
- Make ROP Great Again (command 3)

## Tools

checksec

## Phases

### analysis: Make ROP Great Again

Challenge source: checksec output: The challenge clearly contains a visible buffer overflow, but unfortunately, there are no useful pop; ret-type gadgets in the binary, making it difficult to leak the libc address. However, there is a gadget that allows us to write to the memory pointed to by the rbp address: pop rbp; ret gadget is also available: First thing we do is a stack pivot to bss. Then we call gets which internally calls: _IO_getline. We overwrote lower 2B of return address from _IO_get

```c
// gcc mrga.c -fno-stack-protector -fno-pic -no-pie -Wl,-z,now -o chall
#include 

void show_prompt(void);

__attribute__((constructor))
static int init(){
	setbuf(stdin, NULL);
	setbuf(stdout, NULL);
	return 0;
}

int main(void){
	char buf[0x10];

	show_prompt();
	gets(buf);

	return 0;
}

void show_prompt(void){
	puts(">");
}
```

**Expected:** pop     rbp
retn

### analysis: Make ROP Great Again (command 2)

Challenge source: checksec output: The challenge clearly contains a visible buffer overflow, but unfortunately, there are no useful pop; ret-type gadgets in the binary, making it difficult to leak the libc address. However, there is a gadget that allows us to write to the memory pointed to by the rbp address: pop rbp; ret gadget is also available: First thing we do is a stack pivot to bss. Then we call gets which internally calls: _IO_getline. We overwrote lower 2B of return address from _IO_get

Documented artifact:
Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x3fe000)

**Expected:** pop     rbp
retn

### analysis: Make ROP Great Again (command 3)

Challenge source: checksec output: The challenge clearly contains a visible buffer overflow, but unfortunately, there are no useful pop; ret-type gadgets in the binary, making it difficult to leak the libc address. However, there is a gadget that allows us to write to the memory pointed to by the rbp address: pop rbp; ret gadget is also available: First thing we do is a stack pivot to bss. Then we call gets which internally calls: _IO_getline. We overwrote lower 2B of return address from _IO_get

Documented artifact:
lea     rax, [rbp+var_10]
mov     rdi, rax
mov     eax, 0
call    _gets

**Expected:** pop     rbp
retn

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/pwn_Make_ROP_Great_Again.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/pwn_Make_ROP_Great_Again.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
