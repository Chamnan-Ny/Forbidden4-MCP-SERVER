# put syscall address in $s0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD8B3BE87CE979BE`
> Repository: nobodyisnobody/write-ups
> Original path: UTCTF.2023/pwn/Bing.Chilling/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/UTCTF.2023/pwn/Bing.Chilling/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** UTCTF.2023
**Difficulty:** 

## Description

was a pwn challenge from UTCTF 2023 it's a LoongArch 64bit binary to exploit, a simple gets() overflow, it could be seen as an easy introduction to LoongArch64 architecture. I could have almost copy/paste my write-up for Riscv64 exploitation from HackIM.2022 as the two challenges are similar https://github.com/nobodyisnobody/write-ups/tree/main/nullcon.HackIM.2022/pwn/typical.ROP The challenge had only 1 solve (me actually), just because the people are not used to this architecture.

## Concept

was a pwn challenge from UTCTF 2023 it's a LoongArch 64bit binary to exploit, a simple gets() overflow, it could be seen as an easy introduction to LoongArch64 architecture. I could have almost copy/paste my write-up for Riscv64 exploitation from HackIM.2022 as the two challenges are similar https://github.com/nobodyisnobody/write-ups/tree/main/nullcon.HackIM.2022/pwn/typical.ROP The challenge had only 1 solve (me actually), just because the people are not used to this architecture.

## Objective

Reproduce the documented solution for put syscall address in $s0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1 . *A beginning is a very delicate time.
- 1 . *A beginning is a very delicate time.* (command 2)
- 1 . *A beginning is a very delicate time.* (command 3)

## Tools

wget, python, pwntools, gdb, objdump, file, strace

## Phases

### analysis: 1 . *A beginning is a very delicate time.*

so first we need tools: If you don't own a LoongArch computer, you will need an emulator to run the binary. LoongArch64 support has been introduced in qemu version 7.1.0, so if your system does not have a version enough new, you will have to compile qemu yourself with the loongarch support.. you can do something like this: you will get in build/ subdirectory a qemu-loongarch64 binary that you can use to run the challenge binary next, you will need a toolchain to be able to disassemble, compile y

```bash
wget https://download.qemu.org/qemu-7.2.0.tar.xz
tar xf qemu-7.2.0.tar.xz
cd qemu-7.2.0
./configure --target-list=loongarch64-linux-user
make
```

### analysis: 1 . *A beginning is a very delicate time.* (command 2)

so first we need tools: If you don't own a LoongArch computer, you will need an emulator to run the binary. LoongArch64 support has been introduced in qemu version 7.1.0, so if your system does not have a version enough new, you will have to compile qemu yourself with the loongarch support.. you can do something like this: you will get in build/ subdirectory a qemu-loongarch64 binary that you can use to run the challenge binary next, you will need a toolchain to be able to disassemble, compile y

```bash
wget https://ftp.gnu.org/gnu/gdb/gdb-13.1.tar.xz
tar xf gdb-13.1.tar.xz
cd gdb-13.1
mkdir build
cd build
../configure --target=loongarch64-unknown-linux-gnu --prefix=/opt/gdb
make
sudo make install
```

### analysis: 1 . *A beginning is a very delicate time.* (command 3)

so first we need tools: If you don't own a LoongArch computer, you will need an emulator to run the binary. LoongArch64 support has been introduced in qemu version 7.1.0, so if your system does not have a version enough new, you will have to compile qemu yourself with the loongarch support.. you can do something like this: you will get in build/ subdirectory a qemu-loongarch64 binary that you can use to run the challenge binary next, you will need a toolchain to be able to disassemble, compile y

```bash
./cross-tools/bin/loongarch64-unknown-linux-gnu-objdump -axd --disassembler-color=extended-color ./hello | less -r +2120
```

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `UTCTF.2023/pwn/Bing.Chilling/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/UTCTF.2023/pwn/Bing.Chilling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
