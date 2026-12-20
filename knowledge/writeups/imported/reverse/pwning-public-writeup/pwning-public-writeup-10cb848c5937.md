# super hexagon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0200968C07FB528F`
> Repository: pwning/public-writeup
> Original path: hitcon2018/super_hexagon/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/super_hexagon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

Super Hexagon is a AArch64 bios that sets up a full OS stack—with code running at different privilege levels (“rings”, in x86 terminology)—as well as making use of ARM’s “TrustZone” features (which more-or-less just acts as a couple of additional privilege levels). The qemu emulator running this bios has been modified with additional model-specific registers that contain a unique flag for each privilege level they are called from. So, there are six flags available in this challenge, and the goal is to gain code execution within each privilege level to read out the flag via the MSRs.

## Concept

Super Hexagon is a AArch64 bios that sets up a full OS stack—with code running at different privilege levels (“rings”, in x86 terminology)—as well as making use of ARM’s “TrustZone” features (which more-or-less just acts as a couple of additional privilege levels). The qemu emulator running this bios has been modified with additional model-specific registers that contain a unique flag for each privilege level they are called from. So, there are six flags available in this challenge, and the goal is to gain code execution within each privilege level to read out the flag via the MSRs.

## Objective

Reproduce the documented solution for super hexagon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploiting S-EL0
- Exploiting EL2
- Exploiting EL2 (command 2)

## Tools

netcat, python

## Phases

### exploitation: Exploiting S-EL0

S-EL0 is a chunk of Thumb-2 code that actually comes from within the EL0 ELF (the TA_BIN global, for those following along). The EL0 ELF "uploads" this Thumb-2 code via its special tc_init_trustlet() syscall. At higher privilege levels, the BIOS starts up this code inside S-EL0. Then, the EL0 ELF uses its tc_register_wsm() and tc_tci_call() syscalls to establish shared memory regions and interact with the S-EL0 Thumb-2 code. You can’t just use EL0 code exec to upload a print-flag program into S-

```c
void *malloc(unsigned size) {
  if(!malloc_initlaized)
    initialize_malloc();
  size += 0x1f;
  if(size <= 0x1f)
    size = 0x20
  else
    size &= 0xFFFFFFF0;
  ...
}
```

### exploitation: Exploiting EL2

EL2 (the hypervisor) only has one interesting hypercall: el2_map_ipa(ipa, flags) This maps an IPA into the kernel's "physical" address space. This implementation look like this: The bug is that the checks can be bypassed by placing address bits in the flags parameter and page table flags bits in the ipa parameter. This allows mapping RWX memory out of bounds of the reserved memory region in EL2. The exploit does: This maps the virtualization translation table from EL2 into the kernel address spa

```c
void el2_map_ipa(uint64_t ipa, uint64_t flags) {
  uint64_t idx = (ipa >> 12) & 0x1FF;
  if (pa == 0x3b000) {
    // Special case for mapping UART.
    ...
    return;
  }

  // Ensure the requested IPA falls within the reserved kernel memory
  // range at [0x40000000, 0x4003c000)
  if (ipa >= 0x3c000) {
    panic("[VMM] Invalid IPA")
  }

  // Prohibit mapping the IPAs reserved for kernel code writable (not
  // relevant for exploiting EL2).
  if (ipa > 21 << 9)] = (ipa + 0x40000000) | flags;
}
```

### exploitation: Exploiting EL2 (command 2)

EL2 (the hypervisor) only has one interesting hypercall: el2_map_ipa(ipa, flags) This maps an IPA into the kernel's "physical" address space. This implementation look like this: The bug is that the checks can be bypassed by placing address bits in the flags parameter and page table flags bits in the ipa parameter. This allows mapping RWX memory out of bounds of the reserved memory region in EL2. The exploit does: This maps the virtualization translation table from EL2 into the kernel address spa

```python
# ipa_table_base is the address of vttbr_el2_translation_tables inside
# the hypervisor
ipa_table_base = 0x40107000
ipa_table_ipa = 0x7000
# Put the writable flag into the IPA param and or the address into the
# flags param. The resulting translation table entry (made by orring these
# two together) will map IPA 0x7000 RW to 0x40107000 in el2.
map_ipa(ipa_table_ipa | 0x80, 0x443 | ipa_table_base)
```

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/super_hexagon/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/super_hexagon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
