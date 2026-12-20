---
id: ctf-reverse-anti-analysis-techniques-bypasses-code-integrity-self-hashing
name: CTF Reverse - Anti-Analysis Techniques & Bypasses - Code Integrity / Self-Hashing
description: Bypasses: 1. Hardware breakpoints (don't modify code, DR0-DR3) 2. Patch the comparison to always succeed 3. Hook the hash function to return expected value 4. Emulate instead of debug (Unicorn/Qiling — no code modification) 5. Snapshot + restore: dump memory before and after, diff to find checks
category: reverse
triggers: [code integrity self-hashing, general, reverse_engineering, ctf, reverse, anti-analysis, techniques, bypasses, code, integrity]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-anti-analysis-techniques-byp-code-integrity-sel
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Anti-Analysis Techniques & Bypasses - Code Integrity / Self-Hashing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-anti-analysis-techniques-byp-code-integrity-self-hashing-18dde21.json` (`TECH-522E9DA670EB9DC0`)
**Source validation:** `imported`

## When to use

- Code Integrity / Self-Hashing
- general
- reverse_engineering

## Steps

### 1. Recognize Code Integrity / Self-Hashing

Bypasses: 1. Hardware breakpoints (don't modify code, DR0-DR3) 2. Patch the comparison to always succeed 3. Hook the hash function to return expected value 4. Emulate instead of debug (Unicorn/Qiling — no code modification) 5. Snapshot + restore: dump memory before and after, diff to find checks

### 2. Code Integrity / Self-Hashing

Apply the documented code integrity / self-hashing technique with challenge-specific parameters and inspect the result.

```bash
// CRC32 over .text section
uint32_t crc = compute_crc32(text_start, text_size);
if (crc != EXPECTED_CRC) exit(1);  // Code was modified (breakpoints, patches)

// MD5/SHA256 of function bodies
unsigned char hash[32];
SHA256(function_addr, function_size, hash);
if (memcmp(hash, expected_hash, 32) != 0) exit(1);
```

### 3. Code Integrity / Self-Hashing (implementation 2)

Apply the documented code integrity / self-hashing technique with challenge-specific parameters and inspect the result.

```bash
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

## Placeholders to review

`CRC32`, `EXPECTED_CRC`, `SHA256`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
