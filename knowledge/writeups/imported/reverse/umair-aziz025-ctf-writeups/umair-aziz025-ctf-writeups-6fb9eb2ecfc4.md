# ReM3 - Reverse Engineering Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFD11DF12D6020D7`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: KnightCTF 2026/writeups/RE_ReM3.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/RE_ReM3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** KnightCTF 2026
**Difficulty:** 

## Description

Challenge: ReM3 Category: Reverse Engineering Flag: <REDACTED_FLAG>

## Concept

Challenge: ReM3 Category: Reverse Engineering Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for ReM3 - Reverse Engineering Challenge Writeup and recover the flag.

## Prerequisites

- file - Binary identification strings - Initial string extraction (revealed decoys) objdump -d - Disassembly Python3 - Cipher reimplementation and brute force Author: MR. Umair Date: January 20, 2026 Competition: KnightCTF 2026

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Information
- Fake Flags in Strings
- Hash Check (Decoy Path)
- Target Encrypted Data (from .rodata)

## Tools

python, objdump, strings, file

## Phases

### analysis: File Information

Perform the documented File Information step.

```bash
file rem3.ks
rem3.ks: ELF 64-bit LSB executable, x86-64, dynamically linked

ls -lh rem3.ks
-rwxr-xr-x 1 kali kali 500M Jan 20 03:23 rem3.ks
```

### flag_recovery: Fake Flags in Strings

These are decoy flags designed to mislead analysts using simple strings approach.

```bash
strings rem3.ks | grep KCTF
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
```

### analysis: Hash Check (Decoy Path)

At 0x1162-0x116f:

```asm
movabs $0xe76fa3daba5d6f3a,%rax
cmp    %rax,%rdx
je     0x123d  ; Prints fake flag if hash matches
```

### analysis: Target Encrypted Data (from .rodata)

Perform the documented Target Encrypted Data (from .rodata) step.

**Expected:** 0x2160: dc6bbb4dfd25e47ec326  (bytes 0-9)
0x2150: f572ab96fc8d551093c1  (bytes 10-19)
0x2140: fd81465b7e33838f2f    (bytes 20-28)

### analysis: Transform Function Implementation

Perform the documented Transform Function Implementation step.

```python
#!/usr/bin/env python3
import struct
import string

r10 = 0x2f910ed35ca71942
r9 = 0x6a124de908b17733

def transform(data):
    """Replicate the XOR/rotation cipher at 0x14c0"""
    if len(data) != 29:
        data = data[:29] if len(data) > 29 else data + b'\x00' * (29 - len(data))
    data = bytearray(data)
    r8 = 0
    edi = 0
    esi = 0xffffffc3 & 0xffffffff
    
    for i in range(29):
        ebx = i & 7
        shift1 = ebx * 8
        
        # Extract byte from r10
        rax = (r10 >> shift1) & 0xff
        ecx = ((i * 8) + 0x10) & 0x38
        
        # XOR with input
        al = (rax + edi) & 0xff
        al = al ^ data[i]
        edi = (edi + 0x1d) & 0xffffffff
        
        # Rotate left
        r14_val = (r9 >> ecx) & 0xff
        r14_low = r14_val & 0x7
        al = ((al > (8 - r14_low))) & 0xff
        
        # More XOR operations
        r14_val2 = (r9 >> shift1) & 0xff
        al = (al + (esi & 0xff)) & 0xff
        ecx2 = r14_val2 ^ r8
        r8 = (r8 + 0x11) & 0xffffffff
        al = al ^ (ecx2 & 0xff)
        
        # Rotate right
        esi_low = esi & 0x7
        al = ((al >> esi_low) | (al > ecx3) & 0xff
        ecx_final = rbx_val ^ 0xa5
        ecx_final = (ecx_final + esi) & 0xff
        esi = (al + ecx_final) & 0xffffffff
    
    return bytes(data)
```

### exploitation: Brute Force Solver

Since the transformation has cascading dependencies, we use a greedy character-by-character approach:

```python
target = bytes.fromhex('dc6bbb4dfd25e47ec326f572ab96fc8d551093c1fd81465b7e33838f2f')
charset = string.ascii_lowercase + string.ascii_uppercase + string.digits + '_!@#$%'

# Known format: <REDACTED_FLAG>
flag = bytearray(b'<REDACTED_FLAG>')

for pos in range(5, 28):
    best_char = 'A'
    best_match = 0
    
    for c in charset:
        flag[pos] = ord(c)
        out = transform(bytes(flag))
        
        # Count cumulative matching bytes
        cumulative = sum(1 for i in range(pos+1) if out[i] == target[i])
        if cumulative > best_match:
            best_match = cumulative
            best_char = c
    
    flag[pos] = ord(best_char)
    print(f'Position {pos}: {best_char}')

print(f'Flag: {bytes(flag).decode()}')
```

### analysis: Output

Perform the documented Output step.

Documented artifact:
Pos 5: w
Pos 6: 3
Pos 7: L
Pos 8: c
Pos 9: 0
Pos 10: m
Pos 11: 3
Pos 12: _
Pos 13: T
Pos 14: 0
Pos 15: _
Pos 16: t
Pos 17: H
Pos 18: E
Pos 19: _
Pos 20: r
Pos 21: 3
Pos 22: _
Pos 23: w
Pos 24: 0
Pos 25: r
Pos 26: L
Pos 27: D

Flag: <REDACTED_FLAG>

### analysis: Verification

Perform the documented Verification step.

```bash
echo '<REDACTED_FLAG>' | ./rem3.ks
=== KCTF Reverse Challenge ===
Enter flag: Success! Real flag accepted.
```

## Lessons Learned

- Don't Trust Strings: The binary contained multiple fake flags designed to trap lazy reversers 2.
- Understand the Flow: The FNV hash check was a red herring - the real validation used a custom cipher 3.
- Custom Cipher Analysis: The transform used XOR + rotations with position-dependent keys 4.
- Cascading State: Each byte's transformation depended on previous results, requiring character-by-character solving 5.
- Size Padding: The 500MB size was artificial padding to make analysis slower

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `KnightCTF 2026/writeups/RE_ReM3.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/RE_ReM3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
