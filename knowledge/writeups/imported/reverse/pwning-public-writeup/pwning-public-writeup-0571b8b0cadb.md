# launchlink

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-342FD1F06079DEAA`
> Repository: pwning/public-writeup
> Original path: hackasat2020/launchlink/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/launchlink/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

Satellite Internet brought to you by Launchdotcom, first generation prototype, ahead of its time. We've managed to download an early prototype of their payload module. Our team of reverse engineers have analyzed the prototype and developed a suitable emulator for executing the binary firmware extracted from the device. We've included the Emulator and Reverse Engineering notes from our analysis. Provided files are in rfmagic.zip. The challenge binary is challenge.rom which is little-endian MIPS32. A simulator vmips is provided but has some of its debugging functionality disabled.

## Concept

As this is a MIPS binary, we cannot use our favorite tool, Hex-Rays, though this may change in the future. Instead, we used Ghidra for most of the reversing and bug hunting. Using your preferred reverse engineering tool, open the binary with a base address of 0xBFC00000. Additionally, you want to map some RAM at 0xA0000000. Thankfully, the simulator is kind enough to tell us the memory mapping for the hardware peripherals: At BFC004D4, we can see a loop that copies the data section from ROM to RAM. It is useful to do the same operation ourselves so that string references will work. If you are using IDA Pro, you can run something like: The main function initializes some structures then runs a

## Objective

Reproduce the documented solution for launchlink and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution
- Solution (command 2)

## Tools

python, pwntools, ghidra, ida

## Phases

### analysis: Analysis

As this is a MIPS binary, we cannot use our favorite tool, Hex-Rays, though this may change in the future. Instead, we used Ghidra for most of the reversing and bug hunting. Using your preferred reverse engineering tool, open the binary with a base address of 0xBFC00000. Additionally, you want to map some RAM at 0xA0000000. Thankfully, the simulator is kind enough to tell us the memory mapping for the hardware peripherals: At BFC004D4, we can see a loop that copies the data section from ROM to R

Documented artifact:
Mapping ROM image (challenge.rom, 10019 words) to physical address 0x1fc00000
Mapping RAM module (host=..., 2048KB) to physical address 0x0
Mapping Timer device to physical address 0x01010000
Connected IRQ7 to the Timer device
Mapping Flag Device to physical address 0x02008000
Mapping Synova UART to physical address 0x02000000
Connected IRQ3 to the Synova UART
Mapping Synova UART to physical address 0x02000010
Connected IRQ4 to the Synova UART
Connected IRQ5 to the Synova UART

**Expected:** ida_bytes.patch_bytes(0xA0180000, ida_bytes.get_bytes(0xBFC08EF8, 0x9C8C - 0x8EF8))

### exploitation: Solution

First, we need to be able to talk to the binary. This requires understanding that the MAC layer packets have a 3 byte header: type, CRC-16 of data. There are two primary MAC packet types: 0x79 (change block size), and 0xe3 (data packet). By default, each MAC packet is exactly 32 bytes. By sending a change block size packet, we can increase this up to 192 bytes. This will be important because the upper layers may require us to send larger packets. The MAC layer sends the data from a data packet t

Documented artifact:
uint reassemble_length(int st)
{
  uint uVar1;
  uint uVar2;
  int iVar3;

  uVar1 = 0;
  uVar2 = 0;
  iVar3 = 4;
  do {
    iVar3 = *(int *)(st + iVar3 * 4);
    if (iVar3 != 0) {
      uVar1 = uVar1 + *(byte *)(iVar3 + 4) & 0xffff;
    }
    uVar2 = uVar2 + 1 & 0xff;
    iVar3 = uVar2 + 4;
  } while (uVar2 <= *(byte *)(st + 0x52));
  return uVar1;
}

undefined4 do_reassemble(int st,int buf,uint bufsz,undefined2 *actualsz)
{
  uint uVar1;
  undefined4 uVar2;
  undefined4 *puVar3;
  int *piVar4;
  int iVar5;

  uVar1 = reassemble_length();
  uVar2 = 0;
  if (uVar1 <= bufsz) {
    piVar4 = (int *)(st + 0x10);
    iVar5 = 0;
    do {
      puVar3 = (undefined4 *)*piVar4;
      if (puVar3 != (undefined4 *)0x0) {
        memcpy(buf + iVar5,*puVar3,(uint)*(byte *)(puVar3 + 1));
        iVar5 = iVar5 + (uint)*(byte *)(*piVar4 + 4);
      }
      piVar4 = piVar4 + 1;
      uVar2 = 1;
    } while (piVar4 != (int *)(st + 0x50));
    *actualsz = (short)iVar5;
  }
  return

### exploitation: Solution (command 2)

First, we need to be able to talk to the binary. This requires understanding that the MAC layer packets have a 3 byte header: type, CRC-16 of data. There are two primary MAC packet types: 0x79 (change block size), and 0xe3 (data packet). By default, each MAC packet is exactly 32 bytes. By sending a change block size packet, we can increase this up to 192 bytes. This will be important because the upper layers may require us to send larger packets. The MAC layer sends the data from a data packet t

Documented artifact:
jal     malloc_
move    $a0, $s4
...
move    $a2, $s2
move    $a1, $s0
move    $a0, $t0
...
jal     memcpy
nop
lw      $a0, 0x30($s1)
move    $a1, $s3
jal     uart_transmit
move    $a2, $s4

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/launchlink/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/launchlink/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
