---
name: elf-checksec-strings
description: Triage an ELF binary, check mitigations, and recover embedded flag strings.
category: pwn
triggers: [elf, binary, checksec, pwn, overflow, rop, reverse, executable]
tools: [file, checksec, readelf, strings, objdump]
requires: [attachment]
auto: true
trusted: true
priority: 77
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-t3-escaping-the-blizzard-97cdea]
references: [skill:pwn-category-overview, skill:challenge-t3-escaping-the-blizzard-97cdea]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# ELF checksec and string triage

Use when the challenge provides an executable, shared object, or mentions
checksec, ROP, buffer overflow, or binary exploitation.

## Steps

### 1. Identify the binary and its mitigations

```bash
file "{attachment}"
checksec --file="{attachment}" 2>/dev/null || true
readelf -hW "{attachment}" 2>/dev/null | head -40
```

### 2. Recover embedded strings and symbols

```bash
strings -a -n 4 "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|token|password|\{' | head -120 || true
readelf -sW "{attachment}" 2>/dev/null | grep -aE 'flag|win|secret|main' | head -40 || true
```

### 3. Inspect the validation path

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|win' | head -60 || true
objdump -s -j .rodata "{attachment}" 2>/dev/null | head -80 || true
```

## Expected

The flag is embedded in `.rodata`, printed by a win function, or compared in
the validation path.

## Failure modes

- Stripped and packed: use `strings`, entropy analysis, and Ghidra/IDA.
- No visible flag: trace the comparison with gdb and inspect runtime memory.
- PIE/ASLR: compute offsets from the binary base before building a ROP chain.
