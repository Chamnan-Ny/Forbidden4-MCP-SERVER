---
id: challenge-house-of-rabbit-cebdec
name: House of Rabbit
description: The House of Rabbit technique involves either modifying the size of a fastbin chunk to create overlapping chunks or manipulating the fd pointer to create fake chunks. This allows attackers to forge legitimate chunks in the heap, enabling various forms of exploitation. Understanding and practicing these steps will enhance your heap exploitation skills. Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the offic
category: pwn
triggers: [house of rabbit, heap_exploitation, unknown, house, rabbit]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-a40dd10910c9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# House of Rabbit

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-a40dd10910c9.json` (`TECH-4A93C5A68DDA949E`)
**Source validation:** `imported`

## When to use

- House of Rabbit
- heap_exploitation
- Unknown

## Steps

### 1. POC 1: Modify the Size of a Fastbin Chunk

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```bash
unsigned long* chunk1 = malloc(0x40);  // Allocates a chunk of 0x40 bytes at 0x602000
unsigned long* chunk2 = malloc(0x40);  // Allocates another chunk of 0x40 bytes at 0x602050
malloc(0x10);                          // Allocates a small chunk to change the fastbin state
```

### 2. POC 1: Modify the Size of a Fastbin Chunk (command 2)

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```bash
free(chunk1);  // Frees the chunk at 0x602000
free(chunk2);  // Frees the chunk at 0x602050
```

### 3. POC 1: Modify the Size of a Fastbin Chunk (command 3)

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```bash
chunk1[-1] = 0xa1;  // Modify the size of chunk1 to 0xa1 (stored just before the chunk at chunk1[-1])
```

### 4. POC 2: Modify the FD Pointer

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```bash
unsigned long* chunk1 = malloc(0x40);  // Allocates a chunk of 0x40 bytes at 0x602000
unsigned long* chunk2 = malloc(0x100); // Allocates a chunk of 0x100 bytes at 0x602050
```

### 5. POC 2: Modify the FD Pointer (command 2)

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```bash
chunk2[1] = 0x31;  // Fake chunk size 0x30
chunk2[7] = 0x21;  // Next fake chunk
chunk2[11] = 0x21; // Next-next fake chunk
```

### 6. POC 2: Modify the FD Pointer (command 3)

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```bash
free(chunk1);  // Frees the chunk at 0x602000
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
