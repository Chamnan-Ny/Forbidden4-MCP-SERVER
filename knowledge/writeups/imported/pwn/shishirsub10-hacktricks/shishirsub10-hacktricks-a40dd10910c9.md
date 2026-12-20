# House of Rabbit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A93C5A68DDA949E`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/libc-heap/house-of-rabbit.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/house-of-rabbit.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

The House of Rabbit technique involves either modifying the size of a fastbin chunk to create overlapping chunks or manipulating the fd pointer to create fake chunks. This allows attackers to forge legitimate chunks in the heap, enabling various forms of exploitation. Understanding and practicing these steps will enhance your heap exploitation skills. Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks\_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

The House of Rabbit technique involves either modifying the size of a fastbin chunk to create overlapping chunks or manipulating the fd pointer to create fake chunks. This allows attackers to forge legitimate chunks in the heap, enabling various forms of exploitation. Understanding and practicing these steps will enhance your heap exploitation skills. Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks\_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

1. Create Overlapping Chunks: To have one chunk overlap with another, allowing for further heap manipulations. 2. Forge Fake Chunks: To trick the allocator into treating a fake chunk as a legitimate chunk during heap operations.

## Prerequisites

- 1. Ability to Modify Fastbin fd Pointer or Size: This means you can change the forward pointer of a chunk in the fastbin or its size. 2. Ability to Trigger malloc_consolidate: This can be done by either allocating a large chunk or merging the top chunk, which forces the heap to consolidate chunks.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- POC 1: Modify the Size of a Fastbin Chunk
- POC 1: Modify the Size of a Fastbin Chunk (command 2)
- POC 1: Modify the Size of a Fastbin Chunk (command 3)
- POC 2: Modify the FD Pointer

## Phases

### analysis: POC 1: Modify the Size of a Fastbin Chunk

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```cpp
unsigned long* chunk1 = malloc(0x40);  // Allocates a chunk of 0x40 bytes at 0x602000
unsigned long* chunk2 = malloc(0x40);  // Allocates another chunk of 0x40 bytes at 0x602050
malloc(0x10);                          // Allocates a small chunk to change the fastbin state
```

### analysis: POC 1: Modify the Size of a Fastbin Chunk (command 2)

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```cpp
free(chunk1);  // Frees the chunk at 0x602000
free(chunk2);  // Frees the chunk at 0x602050
```

### analysis: POC 1: Modify the Size of a Fastbin Chunk (command 3)

Objective: Create an overlapping chunk by manipulating the size of a fastbin chunk. Step 1: Allocate Chunks We allocate two chunks of 0x40 bytes each. These chunks will be placed in the fastbin list once freed. Step 2: Free Chunks We free both chunks, adding them to the fastbin list. Step 3: Modify Chunk Size We change the size metadata of chunk1 to 0xa1. This is a crucial step to trick the allocator during consolidation. Step 4: Trigger malloc_consolidate Allocating a large chunk triggers the m

```cpp
chunk1[-1] = 0xa1;  // Modify the size of chunk1 to 0xa1 (stored just before the chunk at chunk1[-1])
```

### analysis: POC 2: Modify the FD Pointer

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```cpp
unsigned long* chunk1 = malloc(0x40);  // Allocates a chunk of 0x40 bytes at 0x602000
unsigned long* chunk2 = malloc(0x100); // Allocates a chunk of 0x100 bytes at 0x602050
```

### analysis: POC 2: Modify the FD Pointer (command 2)

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```cpp
chunk2[1] = 0x31;  // Fake chunk size 0x30
chunk2[7] = 0x21;  // Next fake chunk
chunk2[11] = 0x21; // Next-next fake chunk
```

### analysis: POC 2: Modify the FD Pointer (command 3)

Objective: Create a fake chunk by manipulating the fastbin fd pointer. Step 1: Allocate Chunks Explanation: We allocate two chunks, one smaller and one larger, to set up the heap for the fake chunk. Step 2: Create Fake Chunk We write fake chunk metadata into chunk2 to simulate smaller chunks. Step 3: Free Chunk1 Explanation: We free chunk1, adding it to the fastbin list. Step 4: Modify FD of Chunk1 Explanation: We change the forward pointer (fd) of chunk1 to point to our fake chunk inside chunk2

```cpp
free(chunk1);  // Frees the chunk at 0x602000
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/libc-heap/house-of-rabbit.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/house-of-rabbit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
