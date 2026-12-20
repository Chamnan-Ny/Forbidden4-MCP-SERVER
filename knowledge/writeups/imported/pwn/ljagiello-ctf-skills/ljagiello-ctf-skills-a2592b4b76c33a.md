# CTF Pwn - Heap FILE Structure Attacks - Single-Byte Reference Counter Wraparound to UAF (WhiteHat Grand Prix 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F380541EA30DCCE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/heap-fsop.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#fastbin-stdout-vtable-two-stage-hijack-for-pie-full-relro-asis-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

glibc's mp_ (malloc_par) global structure lies near the unsorted bin in libc's data segment. A heap overflow combined with unsorted bin corruption overwrites mp_->bk with an address inside mp_. The mp_ structure contains fields that, when interpreted as a free chunk header, pass unsorted bin validation (size < system_mem). Allocating from this "chunk" grants write access inside mp_, enabling overwrite of malloc_hook. Requires partial ASLR brute-force (1/16 chance) for the heap address alignment.

## Concept

glibc's mp_ (malloc_par) global structure lies near the unsorted bin in libc's data segment. A heap overflow combined with unsorted bin corruption overwrites mp_->bk with an address inside mp_. The mp_ structure contains fields that, when interpreted as a free chunk header, pass unsorted bin validation (size < system_mem). Allocating from this "chunk" grants write access inside mp_, enabling overwrite of malloc_hook. Requires partial ASLR brute-force (1/16 chance) for the heap address alignment.

## Objective

Apply the documented Fastbin stdout Vtable Two-Stage Hijack for PIE + Full RELRO (ASIS CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- When PIE and Full RELRO block GOT overwrite, target libc's stdout FILE structure via fastbin attack, using a two-stage vtable hijack.
- Fastbin stdout Vtable Two-Stage Hijack for PIE + Full RELRO (ASIS CTF 2017)
- A null-byte (off-by-one) heap overflow corrupts the least significant byte of _IO_buf_base in stdin's _IO_FILE structure. This redirects the stdin input buffer pointer to _short_bu
- IO buf base Null Byte Overwrite for stdin Hijack (Tokyo Westerns 2017)
- glibc 2.24+ validates vtable pointers against the _IO_vtables section, rejecting pointers outside that range. Bypass: use unchecked sub-function entries reachable via two-hop deref
- glibc 2.24+ IO FILE Vtable Validation Bypass (HITCON 2017)
- An off-by-one NULL byte creates overlapping heap chunks. Free into the unsorted bin, then use the unsorted bin attack (corrupting bk of an unsorted bin chunk) to overwrite _IO_buf_
- Unsorted Bin Attack on stdin IO buf end (HITCON 2017)
- glibc's mp_ (malloc_par) global structure lies near the unsorted bin in libc's data segment. A heap overflow combined with unsorted bin corruption overwrites mp_->bk with an addres
- Unsorted Bin Corruption via mp Structure (HITCON 2017)
- realloc(ptr, 0) behaves like free(ptr) in many glibc versions, returning the chunk to the freelist while the application may retain the old pointer — creating a use-after-free.
- realloc(ptr, 0) as free() for UAF (AceBear 2018)
- A struct stores its own reference count in a uint8_t field. The object is freed only when refcount == 0, but because the counter wraps at 256, calling the addref() path 256 times b
- Single-Byte Reference Counter Wraparound to UAF (WhiteHat Grand Prix 2018)

## Tools

python, pwntools, file

## Phases

### analysis: Recognize Single-Byte Reference Counter Wraparound to UAF (WhiteHat Grand Prix 2018)

A struct stores its own reference count in a uint8_t field. The object is freed only when refcount == 0, but because the counter wraps at 256, calling the addref() path 256 times brings refcount back to zero while every outstanding handle still holds a live pointer. The next call to release() frees the object — all other handles become dangling.

### exploitation: Single-Byte Reference Counter Wraparound to UAF (WhiteHat Grand Prix 2018)

Apply the documented single-byte reference counter wraparound to uaf (whitehat grand prix 2018) technique with challenge-specific parameters and inspect the result.

```c
struct Book {
    uint8_t refcount;     // 1 byte — vulnerable
    char title[32];
    void (*read)(struct Book*);
};

// 1. create(h0)                    refcount = 1
// 2. dup(h0) → h1 ... h256         refcount wraps 1 → 2 → ... → 0
// 3. release(h1)                   refcount = 255 (underflow) → object freed
// 4. Heap reallocation fills the same chunk with attacker data
// 5. read(h0)                      calls attacker-controlled vtable pointer
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/heap-fsop.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#fastbin-stdout-vtable-two-stage-hijack-for-pie-full-relro-asis-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#io-buf-base-null-byte-overwrite-for-stdin-hijack-tokyo-westerns-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#glibc-224-io-file-vtable-validation-bypass-hitcon-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#unsorted-bin-attack-on-stdin-io-buf-end-hitcon-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#unsorted-bin-corruption-via-mp-structure-hitcon-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#reallocptr-0-as-free-for-uaf-acebear-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-fsop.md#single-byte-reference-counter-wraparound-to-uaf-whitehat-grand-prix-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
