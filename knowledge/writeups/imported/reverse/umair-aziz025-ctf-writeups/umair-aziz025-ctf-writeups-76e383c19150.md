# ReM3 Again - Reverse Engineering Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAA7882F001DEDEB`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: KnightCTF 2026/writeups/RE_ReM3_Again.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/RE_ReM3_Again.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** KnightCTF 2026
**Difficulty:** 

## Description

Challenge: ReM3 Again Category: Reverse Engineering Flag: <REDACTED_FLAG>

## Concept

Challenge: ReM3 Again Category: Reverse Engineering Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for ReM3 Again - Reverse Engineering Challenge Writeup and recover the flag.

## Prerequisites

- file, strings - Initial reconnaissance objdump -d - Disassembly xxd - Hex dump of .rodata section gdb - Dynamic analysis and memory inspection Python - Byte decoding Author: MR. Umair Date: January 21, 2026 Competition: KnightCTF 2026

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Information
- Quick Test
- Key Observations
- Step 1: Prepare Test Input

## Tools

python, gdb, objdump, strings, file

## Phases

### analysis: File Information

Perform the documented File Information step.

```bash
file rem3_again.ks
rem3_again.ks: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV),
dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, not stripped

ls -lh rem3_again.ks
-rwxr-xr-x 1 kali kali 500M Jan 20 04:44 rem3_again.ks
```

### analysis: Quick Test

The binary expects a specific flag format and validates it.

```bash
echo '<REDACTED_FLAG>' | ./rem3_again.ks
=== KCTF Challenge ===
Enter flag: Failed!
```

### analysis: Key Observations

1. Flag Length Check at 0x1103: 2. Multiple Comparison Calls: The eq.constprop.0 function is called 4 times with different target data: Calls 1-3: Check against fake/decoy flags Call 4: Check against the REAL flag 3. Encrypted Data Blocks in .rodata: x_g0/x_g1/x_g2 at 0x2108-0x2128 (decoy) x_f0/x_f1/x_f2 at 0x20d8-0x20f8 (decoy) x_d0/x_d1/x_d2 at 0x20a8-0x20c8 (decoy) x_r0/x_r1/x_r2 at 0x2138-0x2158 (REAL target)

```asm
cmp    $0x26,%rsi    ; Flag must be 38 (0x26) characters
```

### analysis: Step 1: Prepare Test Input

Perform the documented Step 1: Prepare Test Input step.

```bash
echo '<REDACTED_FLAG>' > input.txt
```

### analysis: Step 2: Debug with GDB

Perform the documented Step 2: Debug with GDB step.

```bash
gdb -q ./rem3_again.ks
(gdb) set pagination off
(gdb) set disable-randomization on
(gdb) break eq.constprop.0
(gdb) run < input.txt
```

### analysis: Step 3: Skip to the 4th Comparison

Perform the documented Step 3: Skip to the 4th Comparison step.

Documented artifact:
(gdb) continue   # Skip 1st decoy
(gdb) continue   # Skip 2nd decoy
(gdb) continue   # Skip 3rd decoy
# Now at 4th call - the REAL check

### exfiltration: Step 4: Dump Expected Value

Perform the documented Step 4: Dump Expected Value step.

Documented artifact:
(gdb) x/38xb $rsi
0x7fffffffe650: 0x4b 0x43 0x54 0x46 0x7b 0x61 0x4e 0x30
0x7fffffffe658: 0x54 0x68 0x33 0x72 0x5f 0x72 0x33 0x5f
0x7fffffffe660: 0x49 0x5f 0x68 0x30 0x50 0x45 0x5f 0x79
0x7fffffffe668: 0x30 0x55 0x5f 0x65 0x4e 0x6a 0x30 0x59
0x7fffffffe670: 0x45 0x44 0x5f 0x49 0x54 0x7d

### flag_recovery: Step 5: Decode the Flag

Perform the documented Step 5: Decode the Flag step.

```python
>>> bytes([0x4b,0x43,0x54,0x46,0x7b,0x61,0x4e,0x30,0x54,0x68,0x33,0x72,0x5f,
           0x72,0x33,0x5f,0x49,0x5f,0x68,0x30,0x50,0x45,0x5f,0x79,0x30,0x55,
           0x5f,0x65,0x4e,0x6a,0x30,0x59,0x45,0x44,0x5f,0x49,0x54,0x7d]).decode()
'<REDACTED_FLAG>'
```

### analysis: Verification

Perform the documented Verification step.

```bash
echo '<REDACTED_FLAG>' | ./rem3_again.ks
=== KCTF Challenge ===
Enter flag: Success! Real flag accepted.
Now grab your points. :)
```

## Lessons Learned

- Don't Trust Static Analysis Alone: The binary has multiple decoy checks - dynamic analysis reveals the real validation path.
- GDB is Powerful: Instead of reversing complex ciphers, break at comparison functions and read expected values directly from memory.
- Multiple Comparisons = Red Herring: When you see multiple eq or comparison calls, the last one is often the real check.
- 500MB Size is Padding: The massive file size is just null bytes appended to slow down analysis tools.

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `KnightCTF 2026/writeups/RE_ReM3_Again.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/RE_ReM3_Again.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
