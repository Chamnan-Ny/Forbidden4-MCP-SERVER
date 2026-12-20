# CTF Reverse - Hardware and Advanced Architecture Reversing - Coreboot ROM XOR-Pair Bit-Flip Address Discovery (Hack.lu 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AF0F75752782866`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/platforms-hardware.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#hd44780-lcd-controller-gpio-reconstruction-32c3-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A userspace process hosts a KVM-based VM whose guest "program" is nothing but a sequence of code blocks that end in HLT. The host handler reads KVM_EXIT_HLT, inspects guest registers, and dispatches to the next block by looking up rax in a jump table at 0x2020A0. Reverse the whole program by (1) running the binary under strace -v to capture KVM_GET_REGS/KVM_SET_REGS pairs, (2) dumping each code block from the KVM memory region, and (3) reconstructing the dispatch graph from the host's rax-indexed table.

## Concept

A userspace process hosts a KVM-based VM whose guest "program" is nothing but a sequence of code blocks that end in HLT. The host handler reads KVM_EXIT_HLT, inspects guest registers, and dispatches to the next block by looking up rax in a jump table at 0x2020A0. Reverse the whole program by (1) running the binary under strace -v to capture KVM_GET_REGS/KVM_SET_REGS pairs, (2) dumping each code block from the KVM memory region, and (3) reconstructing the dispatch graph from the host's rax-indexed table.

## Objective

Apply the documented KVM Guest Analysis via ioctl + KVM EXIT HLT Block Chaining (CSAW 2018) technique when a challenge shows the same pattern.

## Prerequisites

- Install: apt install gcc-aarch64-linux-gnu gdb-multiarch qemu-user-static

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- s (alternating command/data phases).
- HD44780 LCD Controller GPIO Reconstruction (32C3 2015)
- s in Ghidra/IDA:
- ARM64/AArch64 Reversing and Exploitation
- Cavium OCTEON network processors implement hardware AES and SHA256 via MIPS Coprocessor 2 (CP2) using dmtc2 (move to CP2) and dmfc2 (move from CP2) instructions. These look like or
- MIPS64 Cavium OCTEON Coprocessor 2 Crypto (SEC-T CTF 2017)
- Silicon Labs EFM32 Cortex-M binary — a flat binary loaded at 0x1000 in Thumb mode.
- EFM32 ARM Microcontroller MMIO AES (SEC-T CTF 2017)
- Boot a floppy/disk image in QEMU with the GDB stub enabled, then attach GDB for full source-level debugging of 16-bit real mode or 32-bit protected mode bootloader code.
- MBR/Bootloader Reversing with QEMU + GDB (Square CTF 2017)
- Game Boy ROMs use the Sharp SM83 (LR35902) CPU, a Z80/8080 hybrid. Load the ROM in the bgb emulator which provides GDB-like debugging: breakpoints, memory inspection, and register
- Game Boy ROM Z80 Analysis in bgb Debugger (Square CTF 2017)
- A userspace process hosts a KVM-based VM whose guest "program" is nothing but a sequence of code blocks that end in HLT. The host handler reads KVM_EXIT_HLT, inspects guest registe
- KVM Guest Analysis via ioctl + KVM EXIT HLT Block Chaining (CSAW 2018)
- A firmware image loads its flag location by XOR-ing two constants from ROM at boot. The challenge service lets the attacker flip a single bit anywhere in the ROM and observe the ne
- Coreboot ROM XOR-Pair Bit-Flip Address Discovery (Hack.lu 2018)

## Tools

python, pwntools, gdb, objdump, file, ghidra, radare2, pycryptodome, strace

## Phases

### analysis: Recognize Coreboot ROM XOR-Pair Bit-Flip Address Discovery (Hack.lu 2018)

A firmware image loads its flag location by XOR-ing two constants from ROM at boot. The challenge service lets the attacker flip a single bit anywhere in the ROM and observe the new flag address. Compute the intended address X = C1 ^ C2, compare against the advertised address, and the bit that differs — always exactly one bit away in a well-designed challenge — tells you which ROM byte + bit pair controls the redirect.

### exploitation: Coreboot ROM XOR-Pair Bit-Flip Address Discovery (Hack.lu 2018)

Apply the documented coreboot rom xor-pair bit-flip address discovery (hack.lu 2018) technique with challenge-specific parameters and inspect the result.

```python
# Two constants in ROM
C1 = 0xEF56BF92
C2 = 0xEF5A3F92
intended = C1 ^ C2          # 0xC8000 per the source
actual   = 0xC0000          # where the flag really lives in memory

diff = intended ^ actual    # 0x08000 → bit 15
# Find the ROM offset that, when a single bit is flipped, produces `actual`.
# The flip must land in either C1 or C2 so the XOR result has bit 15 cleared.
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/platforms-hardware.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#hd44780-lcd-controller-gpio-reconstruction-32c3-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#arm64aarch64-reversing-and-exploitation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#mips64-cavium-octeon-coprocessor-2-crypto-sec-t-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#efm32-arm-microcontroller-mmio-aes-sec-t-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#mbrbootloader-reversing-with-qemu-gdb-square-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#game-boy-rom-z80-analysis-in-bgb-debugger-square-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#kvm-guest-analysis-via-ioctl-kvm-exit-hlt-block-chaining-csaw-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/platforms-hardware.md#coreboot-rom-xor-pair-bit-flip-address-discovery-hacklu-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
