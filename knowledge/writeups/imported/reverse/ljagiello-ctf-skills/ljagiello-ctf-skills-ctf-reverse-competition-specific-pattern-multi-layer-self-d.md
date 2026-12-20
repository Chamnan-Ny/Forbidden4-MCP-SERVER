# CTF Reverse - Competition-Specific Patterns (Part 2) - Multi-Layer Self-Decrypting Binary (DiceCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7738D95680FCFA02`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#multi-layer-self-decrypting-binary-dicectf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(another-onion): Binary with N layers (e.g., 256), each reading 2 key bytes, deriving keystream via SHA-256 NI instructions, XOR-decrypting the next layer, then jumping to it. Must solve within a time limit (e.g., 30 minutes).

## Concept

Apply the documented Multi-Layer Self-Decrypting Binary (DiceCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Multi-Layer Self-Decrypting Binary (DiceCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (another-onion): Binary with N layers (e.g., 256), each reading 2 key bytes, deriving keystream via SHA-256 NI instructions, XOR-decrypting the next layer, then jumping to it. Must
- Multi-Layer Self-Decrypting Binary (DiceCTF 2026)

## Tools

python, file

## Phases

### analysis: Recognize Multi-Layer Self-Decrypting Binary (DiceCTF 2026)

(another-onion): Binary with N layers (e.g., 256), each reading 2 key bytes, deriving keystream via SHA-256 NI instructions, XOR-decrypting the next layer, then jumping to it. Must solve within a time limit (e.g., 30 minutes).

### exploitation: Multi-Layer Self-Decrypting Binary (DiceCTF 2026)

Apply the documented multi-layer self-decrypting binary (dicectf 2026) technique with challenge-specific parameters and inspect the result.

```c
// Map binary's memory at original virtual addresses into solver process
// Compile solver at non-overlapping address: -Wl,-Ttext-segment=0x10000000
void *text = mmap((void*)0x400000, text_size, PROT_RWX, MAP_FIXED|MAP_PRIVATE, fd, 0);
void *bss = mmap((void*)bss_addr, bss_size, PROT_RW, MAP_FIXED|MAP_SHARED, shm_fd, 0);

// Patch read@plt to inject candidate bytes instead of reading stdin
// Patch tail jmp/call to next layer with ret/NOP to return from layer

// Fork-per-candidate: COW gives isolated memory without memcpy
for (int candidate = 0; candidate > 8, candidate & 0xff);
        ((void(*)())layer_addr)();  // Execute layer as function call
        // Check: does decrypted code contain exactly 2 call read@plt?
        if (count_read_calls(next_layer_addr) == 2) signal_found(candidate);
        _exit(0);
    }
}
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#multi-layer-self-decrypting-binary-dicectf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
