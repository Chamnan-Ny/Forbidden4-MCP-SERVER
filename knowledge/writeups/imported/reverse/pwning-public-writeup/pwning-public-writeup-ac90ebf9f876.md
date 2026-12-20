# Abyss

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BEED042668138D7`
> Repository: pwning/public-writeup
> Original path: hitcon2018/abyss/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/abyss/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

This is a 3 stage problem with three flags. We are given several x86-64 binaries: hypervisor.elf: A Linux program which starts a VM using the KVM API. kernel.bin: Code for the VM's kernel. Runs in the VM's ring 0. user.elf: Dynamically linked Linux ELF implementing a simple stack based VM (no RELRO). ld.so.2, libc.so.6: ld and libc from Ubuntu 18.04. Each flag requires getting code execution in one of these binaries.

## Concept

This is a 3 stage problem with three flags. We are given several x86-64 binaries: hypervisor.elf: A Linux program which starts a VM using the KVM API. kernel.bin: Code for the VM's kernel. Runs in the VM's ring 0. user.elf: Dynamically linked Linux ELF implementing a simple stack based VM (no RELRO). ld.so.2, libc.so.6: ld and libc from Ubuntu 18.04. Each flag requires getting code execution in one of these binaries.

## Objective

Reproduce the documented solution for Abyss and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- user.elf
- kernel.bin

## Tools

file

## Phases

### analysis: user.elf

This binary implements a simple stack based VM. It reads a 1024 byte program and executes it. The layout of the VM state is: Most operations check that the stack pointer is nonzero (the stack grows up), but do not check whether the stack pointer is negative. There is also a buggy swap operation which will swap stack[stack_ptr - 1] and stack[stack_ptr - 2] without checking that these are in bounds. Storing a constant at stack slot 0 and executing a swap instruction places the constant into the st

```c
struct vm {
  int stack_ptr;
  int stack[1024];
  int program[1024];
};
```

### analysis: kernel.bin

The vulnerability is in the write syscall: For no apparent reason, the this call copies the data into a heap buffer. The return value of kmalloc is not checked. If the allocator runs out of memory, it returns NULL and the memcpy writes to the kernel code page at 0x0. To exploit this, exhaust memory by allocating a buffer of size 0x1000000 with mmap. We fill that buffer with shellcode and a trampoline to jump to said shellcode. We then call the write syscall on that buffer, which copies it over t

```c
int sys_write(int fd, const void *buf, size_t count) {
  ...
  void* heap_buf = kmalloc(count, 0);
  qmemcpy(pointer, buf, count);
  ...
}
```

**Expected:** return value of kmalloc is not checked.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/abyss/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/abyss/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
