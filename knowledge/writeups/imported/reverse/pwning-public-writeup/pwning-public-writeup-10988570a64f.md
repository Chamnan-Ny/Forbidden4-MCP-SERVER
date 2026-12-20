# EscapeMe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-352A19CA27E70DC2`
> Repository: pwning/public-writeup
> Original path: twctf2018/escapeme/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/escapeme/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

This is a 3 stage problem with three flags. We are given three x86-64 binaries: kvm.elf: A Linux program which starts a VM using the KVM API. kernel.bin: Code for the VM's kernel. Runs in the VM's ring 0. memo-static.elf: Statically linked ELF implementing a "secret memo service" Each flag requires getting code execution in one of these binaries. We are also given a launcher script for the binaries, pow.py. This requests a hashcash proof-of-work, then starts the problem, allowing the user to specify additional "modules" (filenames) that may be loaded by kvm.elf.

## Concept

This is a 3 stage problem with three flags. We are given three x86-64 binaries: kvm.elf: A Linux program which starts a VM using the KVM API. kernel.bin: Code for the VM's kernel. Runs in the VM's ring 0. memo-static.elf: Statically linked ELF implementing a "secret memo service" Each flag requires getting code execution in one of these binaries. We are also given a launcher script for the binaries, pow.py. This requests a hashcash proof-of-work, then starts the problem, allowing the user to specify additional "modules" (filenames) that may be loaded by kvm.elf.

## Objective

Reproduce the documented solution for EscapeMe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Exploitation
- The Bug

## Tools

python, file

## Phases

### analysis: Reversing

This is a fairly standard menu-based service. The binary supports the following functions: Allocate a memo (may only have up to 16) Edit a memo (may only do so once per memo) Delete a memo There is no way to print a memo, but this isn't a problem, since there is no ASLR. A memo is represented by the following structure: At startup, the binary mmaps a page for the array of memos and stores it in a global variable. The memo buffers are heap-allocated, using what appears to be a modified ptmalloc.

```c
struct memo {
  char *buf;  // heap-allocated buffer of size 0x28
  int edited;
};
```

### exploitation: Exploitation

Since we know the address of the memo array (which contains pointers to the heap-alocated buffers), we can bypass the free list unlink checks and overwrite a memo's buffer pointer with an address inside the memo array. This will give us arbitrary write. The goal is to free a fake malloc block that we control. To achieve this, we setup the following allocations: fake1 and fake2 contain a fake malloc chunk which when unlinked, will overwrite fake1's entry in the memo array with a pointer inside of

**Expected:** +-------------------------------+
| head | target | fake1 | fake2 |
+-------------------------------+

### analysis: The Bug

Finding the bug actually involved reversing kvm.elf as well. The munmap syscall releases pages to the physical page allocator by calling the pfree hypercall: pfree(paddr, 0x1000). However, looking at the implementation of pfree in kvm.elf, we see that it ignores the size parameter: it turns out that kvm.elf uses yet another modified ptmalloc for its physical page allocator, and the sizes of allocations are tracked in metadata associated with the allocation. This means that pfree(paddr, 0x1000) c

```c
case HYPERCALL_PFREE:
    res = pfree(regs.rbx);
```

**Expected:** we see that it ignores the size parameter: it turns out that kvm.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/escapeme/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/escapeme/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
