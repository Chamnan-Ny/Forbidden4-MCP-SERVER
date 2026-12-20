# Stone Shop: Integer Overflow in Signed Arithmetic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7F1FADE2ACF50E7`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/pwn/Stoneshop/FesseMisk/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Stoneshop/FesseMisk/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

All prices and coin counts are stored as signed char (8-bit, range -128 to 127). The multiplication happens without any overflow checks. Looking at the decompilation, the key lines are: The char rax_10 = rax_8 * rax_4 line is where it breaks. No overflow checks, so 19 × 13 = 247 wraps to -9 in signed 8-bit. The comparison passes, and var_9 -= rax_10 becomes 100 - (-9) = 109.

## Concept

All prices and coin counts are stored as signed char (8-bit, range -128 to 127). The multiplication happens without any overflow checks. Looking at the decompilation, the key lines are: The char rax_10 = rax_8 * rax_4 line is where it breaks. No overflow checks, so 19 × 13 = 247 wraps to -9 in signed 8-bit. The comparison passes, and var_9 -= rax_10 becomes 100 - (-9) = 109.

## Objective

Reproduce the documented solution for Stone Shop: Integer Overflow in Signed Arithmetic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Vulnerability

## Tools

python, pwntools

## Phases

### analysis: The Vulnerability

All prices and coin counts are stored as signed char (8-bit, range -128 to 127). The multiplication happens without any overflow checks. Looking at the decompilation, the key lines are: The char rax_10 = rax_8 * rax_4 line is where it breaks. No overflow checks, so 19 × 13 = 247 wraps to -9 in signed 8-bit. The comparison passes, and var_9 -= rax_10 becomes 100 - (-9) = 109.

```c
char var_9 = 0x64  // Starting coins: 100
char rax_4 = menu()
char rax_8 = var_10.b
char rax_10 = rax_8 * rax_4  // Overflow
if (rax_10 s> var_9) {
    puts("That's too expensive!");
} else {
    puts("Purchase successful!");
    var_9 -= rax_10;  // Subtracting negative = adding
}
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/pwn/Stoneshop/FesseMisk/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Stoneshop/FesseMisk/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
