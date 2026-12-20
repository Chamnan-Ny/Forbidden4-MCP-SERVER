# CTF Reverse - Competition-Specific Patterns (Part 3) - BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-252AEDEA02D08DBB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#bpf-filter-analysis-via-jit-compilation-to-x64-assembly-midnight-sun-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary creates a raw socket with a BPF (Berkeley Packet Filter) attached. When standard BPF disassemblers fail to produce readable output, enable the kernel's BPF JIT compiler to convert BPF bytecode to native x64 assembly, then read the compiled code from dmesg.

## Concept

Apply the documented BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binary creates a raw socket with a BPF (Berkeley Packet Filter) attached. When standard BPF disassemblers fail to produce readable output, enable the kernel's BPF JIT compiler to c
- BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018)

## Tools

dig

## Phases

### analysis: Recognize BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018)

Binary creates a raw socket with a BPF (Berkeley Packet Filter) attached. When standard BPF disassemblers fail to produce readable output, enable the kernel's BPF JIT compiler to convert BPF bytecode to native x64 assembly, then read the compiled code from dmesg.

### exploitation: BPF Filter Analysis via JIT Compilation to x64 Assembly (Midnight Sun CTF 2018)

Apply the documented bpf filter analysis via jit compilation to x64 assembly (midnight sun ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Enable BPF JIT compilation
echo 1 > /proc/sys/net/core/bpf_jit_enable

# Run the binary, then read JIT-compiled BPF from kernel log
dmesg | grep -A 100 "flen="

# Analysis revealed: expects DNS TXT query on UDP port 3333
dig @target -p 3333 'M4d!bKn3~l' TXT
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#bpf-filter-analysis-via-jit-compilation-to-x64-assembly-midnight-sun-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
