---
id: challenge-house-of-roman-a4563f
name: House of Roman
description: RCE by abusing relative pointers
category: pwn
triggers: [house of roman, heap_exploitation, unknown, house, roman]
tools: [git]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-8680e89c82aa
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# House of Roman

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-8680e89c82aa.json` (`TECH-8585C6C11FA9AAA6`)
**Source validation:** `imported`

## When to use

- House of Roman
- heap_exploitation
- Unknown

## Steps

### 1. Part 1: Fastbin Chunk points to \_\_malloc\_hook

Create several chunks: fastbin_victim (0x60, offset 0): UAF chunk later to edit the heap pointer later to point to the LibC value. chunk2 (0x80, offset 0x70): For good alignment main_arena_use (0x80, offset 0x100) relative_offset_heap (0x60, offset 0x190): relative offset on the 'main\_arena\_use' chunk Then free(main_arena_use) which will place this chunk in the unsorted list and will get a pointer to main_arena + 0x68 in both the fd and bk pointers. Now it's allocated a new chunk fake_libc_chu

```bash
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

### 2. Part 1: Fastbin Chunk points to \_\_malloc\_hook (command 2)

Create several chunks: fastbin_victim (0x60, offset 0): UAF chunk later to edit the heap pointer later to point to the LibC value. chunk2 (0x80, offset 0x70): For good alignment main_arena_use (0x80, offset 0x100) relative_offset_heap (0x60, offset 0x190): relative offset on the 'main\_arena\_use' chunk Then free(main_arena_use) which will place this chunk in the unsorted list and will get a pointer to main_arena + 0x68 in both the fd and bk pointers. Now it's allocated a new chunk fake_libc_chu

```bash
malloc(0x60);
malloc(0x60);
uint8_t* malloc_hook_chunk = malloc(0x60);
```

### 3. Part 2: Unsorted\_bin attack

For more info you can check: {% content-ref url="unsorted-bin-attack.md" %} unsorted-bin-attack.md {% endcontent-ref %} But basically it allows to write main_arena + 0x68 to any location by specified in chunk->bk. And for the attack we choose malloc_hook. Then, after overwriting it we will use a relative overwrite) to point to a one_gadget. For this we start getting a chunk and putting it into the unsorted bin: Use an UAF in this chunk to point unsorted_bin_ptr->bk to the address of malloc_hook

```bash
uint8_t* unsorted_bin_ptr = malloc(0x80);	
malloc(0x30); // Don't want to consolidate

puts("Put chunk into unsorted_bin\n");
// Free the chunk to create the UAF
free(unsorted_bin_ptr);
```

## Placeholders to review

`UAF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
