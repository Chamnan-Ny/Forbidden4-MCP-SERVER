# Olympic CTF 2014: As seen on DEFCON

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CDBAC38E2319056`
> Repository: ctfs/write-ups-2014
> Original path: olympic-ctf-2014/as-seen-on-defcon/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/olympic-ctf-2014/as-seen-on-defcon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Olympic CTF 2014
**Difficulty:** 

## Description

This is a reference to DEF CON 2006’s trivia challenge which went like this: EBFE is to x86 as is to PowerPC. This time we have to find the ARM64 equivalent. Let’s see what kind of instruction EBFE is: Okay, so \xEB\xFE is a jmp instruction. ARM doesn’t have jmp instructions though — it uses b instructions (branches) instead. Let’s see which opcode b maps to: So the 32-bit instruction word for b is 0x14000000. Since ARM64 is little-endian, this becomes 00000014. The answer is 00000014.

## Concept

This is a reference to DEF CON 2006’s trivia challenge which went like this: EBFE is to x86 as is to PowerPC. This time we have to find the ARM64 equivalent. Let’s see what kind of instruction EBFE is: Okay, so \xEB\xFE is a jmp instruction. ARM doesn’t have jmp instructions though — it uses b instructions (branches) instead. Let’s see which opcode b maps to: So the 32-bit instruction word for b is 0x14000000. Since ARM64 is little-endian, this becomes 00000014. The answer is 00000014.

## Objective

Reproduce the documented solution for Olympic CTF 2014: As seen on DEFCON and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

objdump, file

## Phases

### analysis: Write-up

This is a reference to DEF CON 2006’s trivia challenge which went like this: EBFE is to x86 as is to PowerPC. This time we have to find the ARM64 equivalent. Let’s see what kind of instruction EBFE is: Okay, so \xEB\xFE is a jmp instruction. ARM doesn’t have jmp instructions though — it uses b instructions (branches) instead. Let’s see which opcode b maps to: So the 32-bit instruction word for b is 0x14000000. Since ARM64 is little-endian, this becomes 00000014. The answer is 00000014.

```bash
echo -ne '\xEB\xFE' | ndisasm -
00000000  EBFE              jmp short 0x0
```

### analysis: Write-up (command 2)

This is a reference to DEF CON 2006’s trivia challenge which went like this: EBFE is to x86 as is to PowerPC. This time we have to find the ARM64 equivalent. Let’s see what kind of instruction EBFE is: Okay, so \xEB\xFE is a jmp instruction. ARM doesn’t have jmp instructions though — it uses b instructions (branches) instead. Let’s see which opcode b maps to: So the 32-bit instruction word for b is 0x14000000. Since ARM64 is little-endian, this becomes 00000014. The answer is 00000014.

```bash
echo 'b .' | aarch64-linux-gnu-as
aarch64-linux-gnu-objdump -d a.out

a.out:     file format elf64-littleaarch64

Disassembly of section .text:

0000000000000000 :
   0:   14000000        b       0
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `olympic-ctf-2014/as-seen-on-defcon/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/olympic-ctf-2014/as-seen-on-defcon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
