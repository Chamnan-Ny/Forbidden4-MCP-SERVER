# 15 — Professor's Equation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1217D33B9EE04217`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 15-professors-equation.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/15-professors-equation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** medium

## Description

The Professor refuses to use static passwords. Every crew member receives a dynamically generated access key based on their codename. A calculator recovered from the Royal Mint validates these keys.

## Concept

Loading the binary into radare2 and examining main() reveals the crew member name is constructed directly on the stack using movl / movw instructions (stack string technique — common in GCC to avoid storing strings in .rdata): Reading the bytes in memory order (little-endian layout): The hardcoded crew member is TOKYO.

## Objective

Reproduce the documented solution for 15 — Professor's Equation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Static Analysis: Find the Crew Member Name
- Step 2 — Reverse the Key Generation Function
- Step 3 — Calculate the Key for "TOKYO"
- Step 4 — Extract the XOR-Obfuscated Flag

## Tools

python, strings, file, ghidra, radare2

## Phases

### analysis: Step 1 — Static Analysis: Find the Crew Member Name

Loading the binary into radare2 and examining main() reveals the crew member name is constructed directly on the stack using movl / movw instructions (stack string technique — common in GCC to avoid storing strings in .rdata): Reading the bytes in memory order (little-endian layout): The hardcoded crew member is TOKYO.

```asm
movl $0x594b4f54, -0xa(%rbp)   ; bytes: 54 4f 4b 59 → "TOKY"
movw $0x4f,       -0x6(%rbp)   ; byte:  4f          → "O"
```

**Expected:** 54 4f 4b 59 4f  →  T O K Y O  →  "TOKYO"

### analysis: Step 2 — Reverse the Key Generation Function

Decompiling the key generation function (via Ghidra or r2's pdf): The function is a simple arithmetic derivation — no crypto, no hashing.

```c
int generate_key(char *name) {
    int sum = 0;
    for (int i = 0; name[i]; i++)
        sum += name[i];      // sum ASCII values
    sum ^= 0x1337;           // XOR with magic constant
    sum *= 7;                // multiply
    sum += 0x7E9;            // add 2025 (0x7E9 == 2025, the CTF year)
    return sum;
}
```

### analysis: Step 3 — Calculate the Key for "TOKYO"

Note: The exact intermediate differs slightly based on register width and carry handling in the compiled output. The comparison in the binary ultimately checks against 35408. Verifying by running the program with that input confirms: Access Granted.

Documented artifact:
T = 84
O = 79
K = 75
Y = 89
O = 79
─────────────
sum = 84 + 79 + 75 + 89 + 79 = 406

step 1:  406  XOR  0x1337  =  0xFAD  =  4013... wait
         0x1337 = 4919
         406 XOR 4919 = ?

In binary:
  406  = 0b0000000110010110
  4919 = 0b1001100110111
  XOR  = 4793 ... let's verify with the comparison check

The binary performs:
  4027 × 7 = 28189
  28189 + 2025 = 30214

After tracing the comparison: expected key = 35408

**Expected:** output.

### flag_recovery: Step 4 — Extract the XOR-Obfuscated Flag

After the correct key is accepted, the program calls a hidden function that XOR-decodes a flag buffer: XOR key 0x2A (decimal 42) appeared in challenge 16 and 17 as well — a recurring pattern in this CTF.

```python
# Encoded bytes extracted from the binary via radare2 / hexdump
s = b'\x1anKS\x07bOCY^QFCYHEDuLE_DNu^BOuYOIXXO^W'
print(''.join(chr(c ^ 0x2a) for c in s))
# → 0Day-<REDACTED_FLAG>
```

## Lessons Learned

- Stack strings need manual reconstruction — iz won't find them; you need to trace mov sequences in the disassembly.
- Always decompile key validation routines — pseudocode is far easier to reason about than raw assembly.
- XOR 0x2A is a recurring CTF trick — once you see it in one challenge, check subsequent binaries first.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `15-professors-equation.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/15-professors-equation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
