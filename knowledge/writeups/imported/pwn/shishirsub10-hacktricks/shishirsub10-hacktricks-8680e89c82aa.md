# House of Roman

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8585C6C11FA9AAA6`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/libc-heap/house-of-roman.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/house-of-roman.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

RCE by abusing relative pointers

## Concept

RCE by abusing relative pointers

## Objective

RCE by abusing relative pointers

## Prerequisites

- Edit fastbin and unsorted bin pointers 12 bits of randomness must be brute forced (0.02% chance) of working

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1: Fastbin Chunk points to \_\_malloc\_hook
- Part 1: Fastbin Chunk points to \_\_malloc\_hook (command 2)
- Part 2: Unsorted\_bin attack

## Tools

git

## Phases

### analysis: Part 1: Fastbin Chunk points to \_\_malloc\_hook

Create several chunks: fastbin_victim (0x60, offset 0): UAF chunk later to edit the heap pointer later to point to the LibC value. chunk2 (0x80, offset 0x70): For good alignment main_arena_use (0x80, offset 0x100) relative_offset_heap (0x60, offset 0x190): relative offset on the 'main\_arena\_use' chunk Then free(main_arena_use) which will place this chunk in the unsorted list and will get a pointer to main_arena + 0x68 in both the fd and bk pointers. Now it's allocated a new chunk fake_libc_chu

```c
/*
Current heap layout: 
	0x0:   fastbin_victim       - size 0x70 
	0x70:  alignment_filler     - size 0x90
	0x100: fake_libc_chunk      - size 0x70 (contains a fd ptr to main_arena + 0x68)
	0x170: leftover_main        - size 0x20
	0x190: relative_offset_heap - size 0x70 

	bin layout: 
			fastbin:  fastbin_victim -> relative_offset_heap
			unsorted: leftover_main
*/
```

### analysis: Part 1: Fastbin Chunk points to \_\_malloc\_hook (command 2)

Create several chunks: fastbin_victim (0x60, offset 0): UAF chunk later to edit the heap pointer later to point to the LibC value. chunk2 (0x80, offset 0x70): For good alignment main_arena_use (0x80, offset 0x100) relative_offset_heap (0x60, offset 0x190): relative offset on the 'main\_arena\_use' chunk Then free(main_arena_use) which will place this chunk in the unsorted list and will get a pointer to main_arena + 0x68 in both the fd and bk pointers. Now it's allocated a new chunk fake_libc_chu

```c
malloc(0x60);
malloc(0x60);
uint8_t* malloc_hook_chunk = malloc(0x60);
```

### exploitation: Part 2: Unsorted\_bin attack

For more info you can check: {% content-ref url="unsorted-bin-attack.md" %} unsorted-bin-attack.md {% endcontent-ref %} But basically it allows to write main_arena + 0x68 to any location by specified in chunk->bk. And for the attack we choose malloc_hook. Then, after overwriting it we will use a relative overwrite) to point to a one_gadget. For this we start getting a chunk and putting it into the unsorted bin: Use an UAF in this chunk to point unsorted_bin_ptr->bk to the address of malloc_hook

```c
uint8_t* unsorted_bin_ptr = malloc(0x80);	
malloc(0x30); // Don't want to consolidate

puts("Put chunk into unsorted_bin\n");
// Free the chunk to create the UAF
free(unsorted_bin_ptr);
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/libc-heap/house-of-roman.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/house-of-roman.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
