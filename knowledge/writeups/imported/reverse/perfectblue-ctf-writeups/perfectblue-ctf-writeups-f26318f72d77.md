# Rootpower

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6048BCC4EC86193F`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/GoogleCTF-2020/rootpower/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/rootpower/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2020
**Difficulty:** 

## Description

Public 2020 write-up for Rootpower.

## Concept

Reproduce the documented solution for Rootpower and recover the flag.

## Objective

Reproduce the documented solution for Rootpower and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# file initramfs-linux.img
initramfs-linux.img: ASCII cpio archive (SVR4 with no CRC)
# cpio -id < ../_initramfs-linux.img
# ls kernel/firmware/acpi/ssdt.aml
kernel/firmware/acpi/ssdt.aml
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
// https://wiki.osdev.org/PS/2_Keyboard
// https://wiki.osdev.org/%228042%22_PS/2_Controller
// https://www.kernel.org/doc/html/latest/admin-guide/acpi/ssdt-overlays.html
// https://uefi.org/sites/default/files/resources/ACPI_6_3_final_Jan30.pdf
// https://www.blackhat.com/presentations/bh-federal-06/BH-Fed-06-Heasman.pdf
/*
root@hax:~/vm/mnt# cat /proc/ioports
0000-0cf7 : PCI Bus 0000:00
  0000-001f : dma1
  0020-0021 : pic1
  0040-0043 : timer0
  0050-0053 : timer1
  0060-0060 : keyboard
  0064-0064 : keyboard
*/

/*
 * Intel ACPI Component Architecture
 * AML/ASL+ Disassembler version 20200110 (64-bit version)
 * Copyright (c) 2000 - 2020 Intel Corporation
 * 
 * Disassembling to symbolic ASL+ operators
 *
 * Disassembly of iASLxaMYbT.aml, Sat Aug 22 21:54:49 2020
 *
 * Original Table Header:
 *     Signature        "SSDT"
 *     Length           0x000001FD (509)
 *     Revision         0x02
 *     Checksum         0xF6
 *     OEM ID           ""
 *     OEM Table ID     ""
 *     OEM Revision     0x00000000 (0)
 *     Compiler ID      "INTL"
 *     Compiler Version 0x20190509 (538510601)
 */
DefinitionBlock ("", "SSDT", 2, "", "", 0x00000000)
{
    Device (CHCK)
    {
        Na

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/GoogleCTF-2020/rootpower/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/rootpower/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
