# 17 — Escape From The Mint-AMRRISH ROSHAN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86B61581C4FA5F08`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 17-escape-from-the-mint.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/17-escape-from-the-mint.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** hard

## Description

Authorities recovered a suspicious executable from a command server abandoned during the escape. The program validates a secret code before revealing the final route. Multiple protection mechanisms were layered together.

## Concept

Key observations: VirtualProtect in imports → the binary might modify its own code pages at runtime. This is a red herring here, but worth noting. reveal_flag function name → there is a dedicated flag-reveal routine. Find it. MINT_20 prefix → the input validation expects a code starting with this string (also a decoy).

## Objective

Reproduce the documented solution for 17 — Escape From The Mint-AMRRISH ROSHAN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Static Analysis: Interesting Strings
- Step 2 — Disassemble and Analyze Functions
- Step 3 — Locate and Decode the XOR Buffer in reveal_flag()
- Step 3 — Locate and Decode the XOR Buffer in reveal_flag() (command 2)

## Tools

python, strings, file, ghidra, radare2

## Phases

### analysis: Step 1 — Static Analysis: Interesting Strings

Key observations: VirtualProtect in imports → the binary might modify its own code pages at runtime. This is a red herring here, but worth noting. reveal_flag function name → there is a dedicated flag-reveal routine. Find it. MINT_20 prefix → the input validation expects a code starting with this string (also a decoy).

```bash
strings escape_from_the_mint.exe

escape_from_the_mint.c
reveal_flag
VirtualProtect           ← self-modifying code hint (misdirection)
Enter escape code:
MINT_20
Access denied.
```

**Expected:** reveal_flag function name → there is a dedicated flag-reveal routine.

### analysis: Step 2 — Disassemble and Analyze Functions

Loading into radare2 and running afl: main() calls validate_code(). Only if validation passes does it call reveal_flag(). But reveal_flag() is a standalone function — and its XOR buffer can be decoded without ever satisfying the validator.

Documented artifact:
sym.main
sym.validate_code      ← handles "MINT_20..." input
sym.reveal_flag        ← this is what we want
sym.xor_decode         ← helper, called by reveal_flag

**Expected:** reveal_flag().

### flag_recovery: Step 3 — Locate and Decode the XOR Buffer in reveal_flag()

Inside reveal_flag(), encoded bytes are loaded into a stack buffer using movabs instructions (a common pattern for embedding byte arrays inline in x86-64): A loop then XOR-decodes and prints each byte: Extracting the encoded buffer from the disassembly and decoding: The XOR key is 0x2A — consistent with challenges 15 and 16. At this point in the CTF, this key should be your first guess.

```asm
; Inside reveal_flag():
movabs rax, 0x59_4f_4b_4f_54_6e_61_1a
mov    QWORD PTR [rbp-0x30], rax
...
; (continues for full buffer length)
```

### flag_recovery: Step 3 — Locate and Decode the XOR Buffer in reveal_flag() (command 2)

Inside reveal_flag(), encoded bytes are loaded into a stack buffer using movabs instructions (a common pattern for embedding byte arrays inline in x86-64): A loop then XOR-decodes and prints each byte: Extracting the encoded buffer from the disassembly and decoding: The XOR key is 0x2A — consistent with challenges 15 and 16. At this point in the CTF, this key should be your first guess.

```c
// Ghidra decompilation
void reveal_flag() {
    char buf[] = { /* encoded bytes */ };
    for (int i = 0; i < sizeof(buf); i++) {
        buf[i] ^= 0x2A;
        putchar(buf[i]);
    }
    putchar('\n');
}
```

### flag_recovery: Step 3 — Locate and Decode the XOR Buffer in reveal_flag() (command 3)

Inside reveal_flag(), encoded bytes are loaded into a stack buffer using movabs instructions (a common pattern for embedding byte arrays inline in x86-64): A loop then XOR-decodes and prints each byte: Extracting the encoded buffer from the disassembly and decoding: The XOR key is 0x2A — consistent with challenges 15 and 16. At this point in the CTF, this key should be your first guess.

```python
# Encoded bytes extracted via radare2 pxr / hexdump at the stack setup
encoded = bytes([...])   # extracted from binary
print(''.join(chr(b ^ 0x2a) for b in encoded))
# → 0Day-<REDACTED_FLAG>
```

## Lessons Learned

- VirtualProtect ≠ self-modifying code — importing it doesn't mean the binary actually repurposes code pages in a meaningful way.
- Always verify before going dynamic.
- Name your targets — reveal_flag in afl output is an immediate priority.
- XOR 0x2A appeared in all three final RE challenges — pattern recognition across a CTF's challenge set is a meta-skill.
- Static analysis first, always — dynamic execution costs setup time and can trigger anti-debug traps.
- If you can recover the flag statically, do it.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `17-escape-from-the-mint.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/17-escape-from-the-mint.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
