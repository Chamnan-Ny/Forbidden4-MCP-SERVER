# CTF Reverse - Anti-Analysis Techniques & Bypasses - Code Integrity / Self-Hashing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-522E9DA670EB9DC0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/anti-analysis.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis.md#code-integrity-self-hashing
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Bypasses: 1. Hardware breakpoints (don't modify code, DR0-DR3) 2. Patch the comparison to always succeed 3. Hook the hash function to return expected value 4. Emulate instead of debug (Unicorn/Qiling — no code modification) 5. Snapshot + restore: dump memory before and after, diff to find checks

## Concept

Apply the documented Code Integrity / Self-Hashing technique when a challenge shows the same pattern.

## Objective

Apply the documented Code Integrity / Self-Hashing technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Bypasses: 1. Hardware breakpoints (don't modify code, DR0-DR3) 2. Patch the comparison to always succeed 3. Hook the hash function to return expected value 4. Emulate instead of de
- Code Integrity / Self-Hashing

## Phases

### analysis: Recognize Code Integrity / Self-Hashing

Bypasses: 1. Hardware breakpoints (don't modify code, DR0-DR3) 2. Patch the comparison to always succeed 3. Hook the hash function to return expected value 4. Emulate instead of debug (Unicorn/Qiling — no code modification) 5. Snapshot + restore: dump memory before and after, diff to find checks

### exploitation: Code Integrity / Self-Hashing

Apply the documented code integrity / self-hashing technique with challenge-specific parameters and inspect the result.

```c
// CRC32 over .text section
uint32_t crc = compute_crc32(text_start, text_size);
if (crc != EXPECTED_CRC) exit(1);  // Code was modified (breakpoints, patches)

// MD5/SHA256 of function bodies
unsigned char hash[32];
SHA256(function_addr, function_size, hash);
if (memcmp(hash, expected_hash, 32) != 0) exit(1);
```

### analysis: Code Integrity / Self-Hashing (implementation 2)

Apply the documented code integrity / self-hashing technique with challenge-specific parameters and inspect the result.

```c
// Continuous integrity check in separate thread
void *watchdog(void *arg) {
    while (1) {
        if (compute_crc32(text_start, text_end - text_start) != saved_crc) {
            memset(flag_buffer, 0, flag_len);  // Destroy flag
            exit(1);
        }
        usleep(100000);
    }
}
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/anti-analysis.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis.md#code-integrity-self-hashing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
