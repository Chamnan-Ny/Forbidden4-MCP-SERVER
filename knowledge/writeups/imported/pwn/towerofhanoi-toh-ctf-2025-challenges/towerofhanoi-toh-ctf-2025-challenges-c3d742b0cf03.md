# Milk Processor™

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6297309709F19266`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-milk-processor/solution/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-milk-processor/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

We are given a toy virtual machine with the following memory layout: The main function initializes the VM state, reads up to 4096 bytes of bytecode into vm.instructions, and then calls run_vm() to execute the code.

## Concept

Analyzing the code reveals a vulnerability in the OP_PUSH_REG (0x21) handler. In Ghidra (not cleaned up): In the source code: The bounds check for the PUSH_REG instruction is vm.sp > MAX_STACK_SIZE, which translates to vm.sp > 256. This check is off-by-one, allowing us to perform an extra push when sp is exactly 256. This 257th push overflows the stack buffer, overwriting the sp field which is located immediately after the stack array in the VM struct. Therefore, by pushing 257 times, we can overwrite sp with an arbitrary 32-bit value. Every subsequent push operation then becomes an arbitrary 4-byte write primitive. The destination address is calculated relative to the stack's base address u

## Objective

Reproduce the documented solution for Milk Processor™ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1\. Challenge Recap
- Vulnerability
- Vulnerability (command 2)

## Tools

python, pwntools, gdb, ghidra

## Phases

### analysis: 1\. Challenge Recap

We are given a toy virtual machine with the following memory layout: The main function initializes the VM state, reads up to 4096 bytes of bytecode into vm.instructions, and then calls run_vm() to execute the code.

```c
struct VM {
    unsigned char instructions[4096];
    int32_t       stack[256];
    int32_t       sp;
    int32_t       ip;
    int32_t       regs[8];
    bool          zf, running;
};
```

### analysis: Vulnerability

Analyzing the code reveals a vulnerability in the OP_PUSH_REG (0x21) handler. In Ghidra (not cleaned up): In the source code: The bounds check for the PUSH_REG instruction is vm.sp > MAX_STACK_SIZE, which translates to vm.sp > 256. This check is off-by-one, allowing us to perform an extra push when sp is exactly 256. This 257th push overflows the stack buffer, overwriting the sp field which is located immediately after the stack array in the VM struct. Therefore, by pushing 257 times, we can ove

```c
case 0x21:
    bVar1 = fetch_reg_idx();
    if ((int)vm._5120_4_ < 0x101) { // vm._5120_4_ corresponds to vm.sp
        lVar6 = (long)(int)vm._5120_4_;
        vm._5120_4_ = vm._5120_4_ + 1;
        *(undefined4 *)(vm + (lVar6 + 0x400) * 4) =
                 *(undefined4 *)(vm + ((long)(int)(uint)bVar1 + 0x500) * 4 + 8);
    }
    else {
        vm[0x1429] = '\0';
    }
    break;
```

**Expected:** reveals a vulnerability in the OP_PUSH_REG (0x21) handler.

### analysis: Vulnerability (command 2)

Analyzing the code reveals a vulnerability in the OP_PUSH_REG (0x21) handler. In Ghidra (not cleaned up): In the source code: The bounds check for the PUSH_REG instruction is vm.sp > MAX_STACK_SIZE, which translates to vm.sp > 256. This check is off-by-one, allowing us to perform an extra push when sp is exactly 256. This 257th push overflows the stack buffer, overwriting the sp field which is located immediately after the stack array in the VM struct. Therefore, by pushing 257 times, we can ove

```c
case OP_PUSH_REG:
    r1_idx = fetch_reg_idx();
    if (vm.sp > MAX_STACK_SIZE) {
        vm.running = false;
        break;
    }
    vm.stack[vm.sp++] = vm.regs[r1_idx];
```

**Expected:** reveals a vulnerability in the OP_PUSH_REG (0x21) handler.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-milk-processor/solution/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-milk-processor/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
