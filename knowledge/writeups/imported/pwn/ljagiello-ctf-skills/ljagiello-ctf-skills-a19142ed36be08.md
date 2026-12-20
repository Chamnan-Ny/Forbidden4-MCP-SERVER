# CTF Pwn - Heap Techniques - House of Tangerine — tcache Count + Unsorted Bin Variant

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-753DAD40F2FF0035`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/heap-techniques.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-apple-2-fsop-for-glibc-234-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

After a classic unsafe unlink writes a self-referential pointer into a BSS note table, craft a second fake chunk in BSS whose size spans from the BSS address to the heap's top chunk: size = (heap_top_addr - bss_fake_addr) | PREV_INUSE. Freeing this fake chunk consolidates it with the top chunk, effectively relocating the heap's allocation base into BSS. Subsequent malloc calls return memory overlapping the global pointer table, granting arbitrary read/write.

## Concept

After a classic unsafe unlink writes a self-referential pointer into a BSS note table, craft a second fake chunk in BSS whose size spans from the BSS address to the heap's top chunk: size = (heap_top_addr - bss_fake_addr) | PREV_INUSE. Freeing this fake chunk consolidates it with the top chunk, effectively relocating the heap's allocation base into BSS. Subsequent malloc calls return memory overlapping the global pointer table, granting arbitrary read/write.

## Objective

Apply the documented musl libc Heap Exploitation — Meta Pointer + atexit (UNbreakable 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- When to use: Modern glibc (2.34+) removed free_hook/malloc_hook. House of Apple 2 uses FSOP via _IO_wfile_jumps.
- House of Apple 2 — FSOP for glibc 2.34+ (0xFun 2026)
- Vulnerability: Off-by-one NUL at end of malloc_usable_size clears PREV_INUSE of next chunk.
- House of Einherjar — Off-by-One Null Byte (0xFun 2026)
- Applications may use custom allocators (nginx pools, Apache apr, game engines):
- Custom Allocator Exploitation
- 1. Allocate two adjacent chunks (A and B) 2. Overflow A's data into B's chunk header: Set B's prev_size to A's data size (fake "previous chunk is free") Clear B's PREV_INUSE bit in
- Classic Heap Unlink Attack (Crypto-Cat)
- (atypical-heap): Binary linked against musl libc (not glibc). musl's allocator uses meta structures instead of chunk headers. OOB read leaks meta->mem pointer; arbitrary write redi
- musl libc Heap Exploitation — Meta Pointer + atexit (UNbreakable 2026)
- Trigger unsorted bin allocation without calling free(). Overwrite the top chunk size to a small value via heap overflow. Next large allocation fails the top chunk, forces sysmalloc
- House of Orange
- Forge a fake chunk in attacker-controlled memory (stack, .bss, or heap), then free() it to get it into a bin. Next allocation of that size returns the fake chunk, giving write acce
- House of Spirit
- Corrupt a smallbin chunk's bk pointer to point to a fake chunk in attacker-controlled memory. When the smallbin is used for allocation, the fake chunk gets linked into the bin. A s
- House of Lore
- Overwrite the wilderness (top) chunk's size field with a large value (e.g., 0xffffffffffffffff), then request a carefully calculated allocation to move the heap pointer to an arbit
- House of Force (CSAW CTF 2016)
- Exploit tcache's interaction with smallbin during malloc(). When tcache for a size is not full, malloc() from smallbin will "stash" remaining smallbin chunks into tcache. During st
- tcache Stashing Unlink Attack
- After a classic unsafe unlink writes a self-referential pointer into a BSS note table, craft a second fake chunk in BSS whose size spans from the BSS address to the heap's top chun
- Unsafe Unlink to BSS + Top Chunk Consolidation (SECCON 2016)
- When to use: glibc 2.30+ with heap overflow / UAF that can corrupt a largebin chunk's bk, bk_nextsize, or fd_nextsize. Variants abused in *TravelGraph (2024)* and *Setjmp (2024)* w
- Largebin Attack — Dedicated Technique (TravelGraph / Setjmp 2024)
- :
- tcache 2.39 Changes — Key, Count, and calloc
- When to use: glibc 2.39 (Ubuntu 24.04) where tcache count is 7 and calloc bypasses tcache (libc_calloc goes straight to _int_malloc). House of Tangerine bridges tcache and unsorted
- House of Tangerine — tcache Count + Unsorted Bin Variant

## Tools

python, file, pwntools, strings

## Phases

### analysis: Recognize House of Tangerine — tcache Count + Unsorted Bin Variant

When to use: glibc 2.39 (Ubuntu 24.04) where tcache count is 7 and calloc bypasses tcache (libc_calloc goes straight to _int_malloc). House of Tangerine bridges tcache and unsorted bin to get arbitrary write without a direct overflow into fd.

### exploitation: House of Tangerine — tcache Count + Unsorted Bin Variant

Apply the documented house of tangerine — tcache count + unsorted bin variant technique with challenge-specific parameters and inspect the result.

```python
# 1. Fill tcache 0x40 count to 7
chunks = [malloc(0x40) for _ in range(8)]
for c in chunks[:7]:
    free(c)                      # tcache count = 7 (full)
free(chunks[7])                  # 8th free → unsorted bin (not tcache)
# chunks[7] now in unsorted with fd/bk = main_arena+...

# 2. Corrupt tcache count for 0x40 to 0xff via UAF on tcache_perthread_struct
#    tcache_perthread_struct is allocated at heap base via first malloc
#    Overflow from adjacent chunk into counts[bin_index] byte
edit(overflow_chunk, p16(0xffff))  # set count byte to large value

# 3. Drain tcache to trigger stashing unlink (see tcache Stashing Unlink Attack)
#    Now malloc from largebin will stash remaining chunks into tcache,
#    and corrupted count allows writing main_arena pointer to arbitrary target
for _ in range(7):
    malloc(0x40)

# 4. Corrupt unsorted chunk's bk to target-0x10
edit(unsorted_chunk, bk=target-0x10)
malloc(0x40)  # stashes bk → target gets linked into tcache → next malloc returns target
malloc(0x40)
pwn = malloc(0x40)  # == target → arbitrary write (e.g., __free_hook / _IO_list_all)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/heap-techniques.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-apple-2-fsop-for-glibc-234-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-einherjar-off-by-one-null-byte-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#custom-allocator-exploitation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#classic-heap-unlink-attack-crypto-cat
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#musl-libc-heap-exploitation-meta-pointer-atexit-unbreakable-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-orange
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-spirit
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-lore
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-force-csaw-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#tcache-stashing-unlink-attack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#unsafe-unlink-to-bss-top-chunk-consolidation-seccon-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#largebin-attack-dedicated-technique-travelgraph-setjmp-2024
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#tcache-239-changes-key-count-and-calloc
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/heap-techniques.md#house-of-tangerine-tcache-count-unsorted-bin-variant

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
