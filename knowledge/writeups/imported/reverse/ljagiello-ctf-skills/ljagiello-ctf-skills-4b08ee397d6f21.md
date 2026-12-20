# CTF Reverse - Advanced Tools & Deobfuscation - Custom VM Bytecode Lifting to LLVM IR (Google CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B077DA5298E054CA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#qiling-framework-emulation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

For complex custom VMs, transpile the VM bytecode to LLVM IR and use LLVM's optimization passes to simplify the code, then decompile the optimized IR.

## Concept

For complex custom VMs, transpile the VM bytecode to LLVM IR and use LLVM's optimization passes to simplify the code, then decompile the optimized IR.

## Objective

Apply the documented Custom VM Bytecode Lifting to LLVM IR (Google CTF 2017) technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install retdec-decompiler

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Cross-platform emulation framework built on Unicorn, with OS-level support (syscalls, filesystem, registry).
- Qiling Framework (Emulation)
- Pin-based dynamic binary analysis framework with symbolic execution, taint analysis, and AST simplification.
- Triton (Dynamic Symbolic Execution)
- Trail of Bits' symbolic execution tool. Similar to angr but with native EVM (Ethereum) support.
- Manticore (Symbolic Execution)
- Rizin is the maintained fork of radare2. Cutter is its Qt-based GUI.
- Rizin / Cutter
- LLVM-based decompiler supporting many architectures. Free and open-source.
- RetDec (Retargetable Decompiler)
- For complex custom VMs, transpile the VM bytecode to LLVM IR and use LLVM's optimization passes to simplify the code, then decompile the optimized IR.
- Custom VM Bytecode Lifting to LLVM IR (Google CTF 2017)

## Tools

python, file, ghidra, radare2

## Phases

### analysis: Recognize Custom VM Bytecode Lifting to LLVM IR (Google CTF 2017)

For complex custom VMs, transpile the VM bytecode to LLVM IR and use LLVM's optimization passes to simplify the code, then decompile the optimized IR.

### exploitation: Custom VM Bytecode Lifting to LLVM IR (Google CTF 2017)

Apply the documented custom vm bytecode lifting to llvm ir (google ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Pipeline: VM bytecode → custom disassembler → LLVM IR → optimize → decompile
# 1. Write disassembler for the custom VM opcodes
# 2. Emit LLVM IR for each opcode:
#    INC reg  → %reg = add i32 %reg, 1
#    CDEC reg → conditional decrement
#    CALL fn  → call void @fn()
# 3. Use MCJIT or llc to optimize:
#    opt -O3 -S vm_lifted.ll -o vm_optimized.ll
# 4. Load optimized IR in IDA or decompile with RetDec
# Result: 1300 lines → 150 lines after inlining + constant folding
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools-advanced.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#qiling-framework-emulation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#triton-dynamic-symbolic-execution
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#manticore-symbolic-execution
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#rizin-cutter
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#retdec-retargetable-decompiler
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-advanced.md#custom-vm-bytecode-lifting-to-llvm-ir-google-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
