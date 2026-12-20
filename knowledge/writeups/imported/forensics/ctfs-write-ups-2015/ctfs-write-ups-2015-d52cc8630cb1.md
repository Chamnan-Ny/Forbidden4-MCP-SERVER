# Vancouver BSides CTF 2015: Kicker of Elves

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6170B70D9D4E44E2`
> Repository: ctfs/write-ups-2015
> Original path: bsides-vancouver-ctf-2015/forensics/kicker-of-elves/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/forensics/kicker-of-elves/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Bsides Vancouver CTF 2015
**Difficulty:** 

## Description

by polym We are given an ELF: Executing the ELF does not work, it looks like something is broken or missing. Disassembling the binary with objdump is also a bit harder - it gives an error: Turns out we can fix the binary by following these instructions to disassemble it. In the assembly code of this binary we see a simple XOR with 0x41 == A that encrypts a certain block. In comes a helpful tool named XORSearch that we can use to find the flag automatically: The flag is <REDACTED_FLAG>.

## Concept

by polym We are given an ELF: Executing the ELF does not work, it looks like something is broken or missing. Disassembling the binary with objdump is also a bit harder - it gives an error: Turns out we can fix the binary by following these instructions to disassemble it. In the assembly code of this binary we see a simple XOR with 0x41 == A that encrypts a certain block. In comes a helpful tool named XORSearch that we can use to find the flag automatically: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Vancouver BSides CTF 2015: Kicker of Elves and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

objdump, file

## Phases

### analysis: Write-up

by polym We are given an ELF: Executing the ELF does not work, it looks like something is broken or missing. Disassembling the binary with objdump is also a bit harder - it gives an error: Turns out we can fix the binary by following these instructions to disassemble it. In the assembly code of this binary we see a simple XOR with 0x41 == A that encrypts a certain block. In comes a helpful tool named XORSearch that we can use to find the flag automatically: The flag is <REDACTED_FLAG>

```bash
file koe-118c28da8a435978a957cf3cba03ab20932d94fb
koe-118c28da8a435978a957cf3cba03ab20932d94fb: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), stripped
```

**Expected:** we see a simple XOR with 0x41 == A that encrypts a certain block.

### analysis: Write-up (command 2)

by polym We are given an ELF: Executing the ELF does not work, it looks like something is broken or missing. Disassembling the binary with objdump is also a bit harder - it gives an error: Turns out we can fix the binary by following these instructions to disassemble it. In the assembly code of this binary we see a simple XOR with 0x41 == A that encrypts a certain block. In comes a helpful tool named XORSearch that we can use to find the flag automatically: The flag is <REDACTED_FLAG>

```bash
objdump -D -M intel koe-118c28da8a435978a957cf3cba03ab20932d94fb
gobjdump: koe-118c28da8a435978a957cf3cba03ab20932d94fb: File format not recognized
```

**Expected:** we see a simple XOR with 0x41 == A that encrypts a certain block.

### analysis: Write-up (command 3)

by polym We are given an ELF: Executing the ELF does not work, it looks like something is broken or missing. Disassembling the binary with objdump is also a bit harder - it gives an error: Turns out we can fix the binary by following these instructions to disassemble it. In the assembly code of this binary we see a simple XOR with 0x41 == A that encrypts a certain block. In comes a helpful tool named XORSearch that we can use to find the flag automatically: The flag is <REDACTED_FLAG>

```bash
xorsearch koe-118c28da8a435978a957cf3cba03ab20932d94fb flag
Found XOR 00 position 13BC: flag
Found XOR 41 position 071E: <REDACTED_FLAG>
```

**Expected:** we see a simple XOR with 0x41 == A that encrypts a certain block.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `bsides-vancouver-ctf-2015/forensics/kicker-of-elves/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/forensics/kicker-of-elves/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
