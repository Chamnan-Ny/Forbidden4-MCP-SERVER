# Linker Revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFF923A1D9B6C625`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/CTFs/3kCTF2020/faker/README.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/CTFs/3kCTF2020/faker/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Collection
**Difficulty:** 

## Description

This is heap pwn challenge with the GLIBC given 2.27, the security checks:- Since Seccomp is enabled, we will do an Open/Read/Write ROP chain to read the flag after getting the RIP control.

## Concept

The vulnerability relies in the edit_page function, there exists a UAF vulnerability which can be used to do tamper the metadata of an already free'd chunk.

## Objective

Reproduce the documented solution for Linker Revenge and recover the flag.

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

To exploit this challenge, first off, we take advantage of the fastbin attack, to do so, we first fill the tcache bins of the same size and then malloc 2 chunks and free those chunk Fastbin = [chunk A, 0x6020bd] Now, that being said, doing so, in next allocation, we get chunk A and the next will give us the ability to overwrite data stored at 0x6020bd + 0x10 and beyond. Since there's a page array stored at the BSS section along with the page_size table which is used to store the size of the chun

```py
for i in range(7):
	new(0x68)
	delete(0)
```

**Expected:** show function, what we will do is make use of free@got i.

### exploitation: Exploitation (command 2)

To exploit this challenge, first off, we take advantage of the fastbin attack, to do so, we first fill the tcache bins of the same size and then malloc 2 chunks and free those chunk Fastbin = [chunk A, 0x6020bd] Now, that being said, doing so, in next allocation, we get chunk A and the next will give us the ability to overwrite data stored at 0x6020bd + 0x10 and beyond. Since there's a page array stored at the BSS section along with the page_size table which is used to store the size of the chun

```py
payload  = b'AAA'
payload += p64(0) * 2
payload += p32(0x68) * 8 # size -> int
payload += p32(1) * 3 + p32(0) * 5
payload += p64(elf.got['free']) # ptr[0]
payload += p64(0x6020e0) # ptr[1] = &page_size

edit(0, payload)
```

**Expected:** show function, what we will do is make use of free@got i.

### exploitation: Exploitation (command 3)

To exploit this challenge, first off, we take advantage of the fastbin attack, to do so, we first fill the tcache bins of the same size and then malloc 2 chunks and free those chunk Fastbin = [chunk A, 0x6020bd] Now, that being said, doing so, in next allocation, we get chunk A and the next will give us the ability to overwrite data stored at 0x6020bd + 0x10 and beyond. Since there's a page array stored at the BSS section along with the page_size table which is used to store the size of the chun

```py
page = [free@got, 0x6020e0]
```

**Expected:** show function, what we will do is make use of free@got i.

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/CTFs/3kCTF2020/faker/README.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/CTFs/3kCTF2020/faker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
