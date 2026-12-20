# CTF Reverse - Competition-Specific Patterns (Part 3) - Instruction Counter as Cryptographic State (MetaCTF Flash 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D1CD186E288E3CE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#instruction-counter-as-cryptographic-state-metactf-flash-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Who's Counting?): Hand-written assembly binary uses a dedicated register (e.g., r12) as an instruction counter that increments after nearly every instruction. The counter value feeds into XOR, ROL, and multiply transformations on each input byte, making the entire transformation path-dependent on the number of instructions executed before reaching each byte.

## Concept

Apply the documented Instruction Counter as Cryptographic State (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Instruction Counter as Cryptographic State (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Who's Counting?): Hand-written assembly binary uses a dedicated register (e.g., r12) as an instruction counter that increments after nearly every instruction. The counter value fe
- Instruction Counter as Cryptographic State (MetaCTF Flash 2026)

## Tools

python, gdb

## Phases

### analysis: Recognize Instruction Counter as Cryptographic State (MetaCTF Flash 2026)

(Who's Counting?): Hand-written assembly binary uses a dedicated register (e.g., r12) as an instruction counter that increments after nearly every instruction. The counter value feeds into XOR, ROL, and multiply transformations on each input byte, making the entire transformation path-dependent on the number of instructions executed before reaching each byte.

### exploitation: Instruction Counter as Cryptographic State (MetaCTF Flash 2026)

Apply the documented instruction counter as cryptographic state (metactf flash 2026) technique with challenge-specific parameters and inspect the result.

```python
# Byte-by-byte brute force with emulation
# Since each byte's transformation depends on the counter (which depends
# on all prior instructions), state is path-dependent.

from unicorn import *
from unicorn.x86_const import *

def try_byte(known_prefix, candidate_byte):
    """Emulate binary with known prefix + candidate, check output."""
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    # Map code, stack, data segments
    uc.mem_map(CODE_BASE, 0x10000)
    uc.mem_write(CODE_BASE, binary_code)
    uc.mem_map(STACK_BASE, 0x10000)
    uc.mem_map(DATA_BASE, 0x10000)

    # Write input: known_prefix + candidate
    test_input = known_prefix + bytes([candidate_byte])
    uc.mem_write(DATA_BASE, test_input + b'\x00' * (64 - len(test_input)))

    # Set up registers (rsp, rdi pointing to input, r12 = 0)
    uc.reg_write(UC_X86_REG_RSP, STACK_BASE + 0x8000)
    uc.reg_write(UC_X86_REG_R12, 0)  # instruction counter starts at 0

    try:
        uc.emu_start(CODE_BASE + ENTRY_OFFSET, CODE_BASE + EXIT_OFFSET)
        # Read transformed output, compare against expected
        output = uc.mem_read(OUTPUT_ADDR, len(test_input))
        return output[:len(test_input)] == expected[:len(test_input)]
    except:
        return False

# Recover flag byte by byte
flag = b''
for pos in range(FLAG_LEN):
    for b in range(256):
        if try_byte(flag, b):
            flag += bytes([b])
            print(f"Position {pos}: {chr(b)} -> {flag}")
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#instruction-counter-as-cryptographic-state-metactf-flash-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
