# CTF Reverse - Competition-Specific Patterns (Part 1) - VM Trace Diffing Instead of Full Disassembly (CONFidence CTF 2019 Teaser)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABB743F6AAA204A8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#hidden-emulator-opcodes-ld-preload-key-extraction-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(stubborn-elf): An ELF binary has deliberately corrupted section header table entries, causing standard analysis tools (readelf, objdump, IDA, Ghidra) to crash or produce errors. However, the program headers (which the OS loader uses) are intact, so the binary executes normally. The flag is appended after the corrupted sections, marked with magic bytes.

## Concept

(stubborn-elf): An ELF binary has deliberately corrupted section header table entries, causing standard analysis tools (readelf, objdump, IDA, Ghidra) to crash or produce errors. However, the program headers (which the OS loader uses) are intact, so the binary executes normally. The flag is appended after the corrupted sections, marked with magic bytes.

## Objective

Apply the documented Backdoored Shared Library Detection via String Diffing (Hack.lu CTF 2012) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (CHIP-8): Non-standard opcode FxFF triggers hidden superChipRendrer() → AES-256-CBC decryption. Key derived from binary constants.
- Hidden Emulator Opcodes + LD PRELOAD Key Extraction (0xFun 2026)
- Binary uses cache side channels to implement S-boxes, but ALL cipher parameters (round keys, S-box tables, permutation) are in the binary's data section.
- Spectre-RSB SPN Cipher — Static Parameter Extraction (0xFun 2026)
- (Trianglification): Image divided into triangle regions, each XOR-encrypted with key = (mask * x - y) & 0xFF where mask is unknown (0-255).
- Image XOR Mask Recovery via Smoothness (VuwCTF 2025)
- (Compute It): Binary classifies complex-plane coordinates by Newton's method convergence. The classification results, arranged as a grid, spell out the flag in ASCII art.
- Mathematical Convergence Bitmap (EHAX 2026)
- (Artistic Warmup): Binary renders input text, compares rendered bitmap against expected pixel data stored XOR'd with constant in .rdata. No need to compute — extract expected pixel
- Windows PE XOR Bitmap Extraction + OCR (srdnlenCTF 2026)
- (Cornflake v3.5): Two-stage malware loader — stage 1 uses RC4 username gate, stage 2 downloaded from C2 contains VM-based password validation.
- Two-Stage Loader: RC4 Gate + VM Constraints (srdnlenCTF 2026)
- (Dante's Trial): Game Boy Advance ROM implements a custom VM. Hash function uses FNV-1a variant with uninitialized memory (stays all zeros). Meet-in-the-middle attack splits the se
- GBA ROM VM Hash Inversion via Meet-in-the-Middle (srdnlenCTF 2026)
- (Bedtime): Stripped Rust binary plays N rounds of bounded Nim. Each round has piles and max-move parameter k. Binary uses a PRNG for moves when in a losing position; user must resp
- Sprague-Grundy Game Theory Binary (DiceCTF 2026)
- (Explorer): Rust kernel module implements a 3D maze via /dev/challenge ioctls. Navigate the maze, avoid decoy exits (status=2), find the real exit (status=1), read the flag.
- Kernel Module Maze Solving (DiceCTF 2026)
- (locked-in): Custom stack-based VM runs 16 concurrent threads verifying a 30-char flag. Threads communicate via futex-based channels. Pipeline: input → XOR scramble → transformatio
- Multi-Threaded VM with Channel Synchronization (DiceCTF 2026)
- (Zombie Lockbox): A setuid binary uses strcmp for password validation. The expected password is visible via strings and works under GDB (which drops suid), but fails when run norma
- Backdoored Shared Library Detection via String Diffing (Hack.lu CTF 2012)
- (Private Binary): A custom Linux kernel module (.ko) registers a binfmt handler for non-standard binary formats. When a file with a specific magic number is executed, the kernel mo
- Custom binfmt Kernel Module with RC4 Flat Binaries (BSidesSF 2026)
- (Ran Somewhere): Malware binary has zero visible imports — all API calls are resolved at runtime by hashing symbol names and comparing against pre-computed hash values. The binary
- Hash-Resolved Imports / No-Import Ransomware (BSidesSF 2026)
- (stubborn-elf): An ELF binary has deliberately corrupted section header table entries, causing standard analysis tools (readelf, objdump, IDA, Ghidra) to crash or produce errors. H
- ELF Section Header Corruption for Anti-Analysis (BSidesSF 2026)
- (Go Machine): Go binary runs a 15-handler stack-VM (0123456789OEQLCI dispatch string) whose opcode meanings are rotated by an LCG-driven shuffle handler after every tick. Rewriting
- VM Trace Diffing Instead of Full Disassembly (CONFidence CTF 2019 Teaser)

## Tools

openssl, python, numpy, file, strings, z3, gdb, netcat, objdump, ghidra, pycryptodome, docker

## Phases

### analysis: Recognize VM Trace Diffing Instead of Full Disassembly (CONFidence CTF 2019 Teaser)

(Go Machine): Go binary runs a 15-handler stack-VM (0123456789OEQLCI dispatch string) whose opcode meanings are rotated by an LCG-driven shuffle handler after every tick. Rewriting the interpreter faithfully is painful; the VM actually computes a simple 32-bit hash over 4-character input groups.

### exploitation: VM Trace Diffing Instead of Full Disassembly (CONFidence CTF 2019 Teaser)

Apply the documented vm trace diffing instead of full disassembly (confidence ctf 2019 teaser) technique with challenge-specific parameters and inspect the result.

```python
# Pseudo-code for an IDAPython / gdb conditional-breakpoint tracer
def on_dispatch():
    op  = read_byte(bytecode + pc)
    top = stack[:sp+1]
    print(f"{decode(op)}\t({'|'.join(hex(x) for x in top)})")

# Replay the dumped trace in plain Python; no bytecode parsing, no shuffle logic:
elif line.startswith('save at (0x51)'):
    return stack[top] == expected_hash   # calculated hash lands at mem[0x51]

# Diff trace("abcd") vs trace("dcba") -> the same mul/mod sequence shows up,
# revealing the real algorithm:
def calc_hash(x, mod):
    for _ in range(8):
        x = x * x % mod
    return x * x_original % mod
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#hidden-emulator-opcodes-ld-preload-key-extraction-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#spectre-rsb-spn-cipher-static-parameter-extraction-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#image-xor-mask-recovery-via-smoothness-vuwctf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#mathematical-convergence-bitmap-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#windows-pe-xor-bitmap-extraction-ocr-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#two-stage-loader-rc4-gate-vm-constraints-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#gba-rom-vm-hash-inversion-via-meet-in-the-middle-srdnlenctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#sprague-grundy-game-theory-binary-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#kernel-module-maze-solving-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#multi-threaded-vm-with-channel-synchronization-dicectf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#backdoored-shared-library-detection-via-string-diffing-hacklu-ctf-2012
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#custom-binfmt-kernel-module-with-rc4-flat-binaries-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#hash-resolved-imports-no-import-ransomware-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#elf-section-header-corruption-for-anti-analysis-bsidessf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-ctf.md#vm-trace-diffing-instead-of-full-disassembly-confidence-ctf-2019-teaser

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
