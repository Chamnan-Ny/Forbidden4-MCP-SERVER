# Linker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60F9E9FC6C7FD69F`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/CTFs/3kCTF2020/linker/README.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/CTFs/3kCTF2020/linker/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Collection
**Difficulty:** 

## Description

Use After Free in edit_page function, allowing us to tamper the metadata of a free'd chunk.

## Concept

Use After Free in edit_page function, allowing us to tamper the metadata of a free'd chunk.

## Objective

Reproduce the documented solution for Linker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

checksec, file

## Phases

### exploitation: Exploitation

The exploitation phase is about fastbin attack, we overwrite the chunk's fd pointer to point it before the page table which stores the pointer to the allocated hence, fully taking over the page array and overwrite the data as needed. First, we fill the tcache bins since this challenge is on the GLIBC 2.27:- Now, we allocate 3 chunks, named chunk A & chunk B and chunk C:- Now, the fastbin array looks like:- Now, that being done, we will overwrite the pointers stored in the page table:- Now, the p

```py
for i in range(7):
    add(0x60)
    empty(0)
```

### exploitation: Exploitation (command 2)

The exploitation phase is about fastbin attack, we overwrite the chunk's fd pointer to point it before the page table which stores the pointer to the allocated hence, fully taking over the page array and overwrite the data as needed. First, we fill the tcache bins since this challenge is on the GLIBC 2.27:- Now, we allocate 3 chunks, named chunk A & chunk B and chunk C:- Now, the fastbin array looks like:- Now, that being done, we will overwrite the pointers stored in the page table:- Now, the p

```py
add(0x60) # chunk 0
add(0x60) # chunk 1
add(0x71) # chunk 2
empty(0)  # chunk 0 -> free'd -> 0x70
```

### exploitation: Exploitation (command 3)

The exploitation phase is about fastbin attack, we overwrite the chunk's fd pointer to point it before the page table which stores the pointer to the allocated hence, fully taking over the page array and overwrite the data as needed. First, we fill the tcache bins since this challenge is on the GLIBC 2.27:- Now, we allocate 3 chunks, named chunk A & chunk B and chunk C:- Now, the fastbin array looks like:- Now, that being done, we will overwrite the pointers stored in the page table:- Now, the p

```py
fastbins_array = [chunk[0]]
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/CTFs/3kCTF2020/linker/README.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/CTFs/3kCTF2020/linker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
