# PhysicalTest - Pwn, 256 points (19 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE6B562F73324058`
> Repository: pwning/public-writeup
> Original path: codegate2024/pwn_physicaltest/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/pwn_physicaltest/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Codegate 2024
**Difficulty:** 

## Description

The kernel is a standard 6.9.0 kernel, Linux version 6.9.0 (root@kon20) (gcc (Ubuntu 9.4.0-1ubuntu1~20.04.2) 9.4.0, GNU ld (GNU Binutils for Ubuntu) 2.34) # SMP PREEMPT_DYNAMIC. test.ko is a character device driver. It provides a single character device, /dev/test, with the following file operations: open: Uses alloc_pages to allocate four pages of physical memory, which I called A, B, C, and D. Pages B, C and D are zero-filled, and then the string <REDACTED_FLAG> is written to page D. read: Read the contents of page C. mmap: Pages A, B, and C can be mapped into the user's address space as a single 0x3000-sized mapping. The mapping VMA structure is stored as a *global variable* called backin

## Concept

The kernel is a standard 6.9.0 kernel, Linux version 6.9.0 (root@kon20) (gcc (Ubuntu 9.4.0-1ubuntu1~20.04.2) 9.4.0, GNU ld (GNU Binutils for Ubuntu) 2.34) # SMP PREEMPT_DYNAMIC. test.ko is a character device driver. It provides a single character device, /dev/test, with the following file operations: open: Uses alloc_pages to allocate four pages of physical memory, which I called A, B, C, and D. Pages B, C and D are zero-filled, and then the string <REDACTED_FLAG> is written to page D. read: Read the contents of page C. mmap: Pages A, B, and C can be mapped into the user's address space as a single 0x3000-sized mapping. The mapping VMA structure is stored as a *global variable* called backin

## Objective

Reproduce the documented solution for PhysicalTest - Pwn, 256 points (19 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

netcat, file

## Phases

### exploitation: Exploitation

Exploitation is straightforward. One of the standard approaches is to spray page tables belonging to the process (e.g. by creating many memory mappings) in the hopes that one of the physical pages will contain a page table; overwriting the page table entries then provides arbitrary read/write access to all of physical memory. I've previously performed almost an identical exploit for the SSTIC 2021 challenge, as I documented on my blog. In that challenge we also get access to leaked physical page

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2024/pwn_physicaltest/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/pwn_physicaltest/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
