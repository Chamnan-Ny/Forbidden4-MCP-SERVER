# Nuit du Hack Quals CTF 2015: Clark Kent

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F851F03A3B3EC788`
> Repository: ctfs/write-ups-2015
> Original path: nuit-du-hack-ctf-quals-2015/reverse/clark-kent/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nuit-du-hack-ctf-quals-2015/reverse/clark-kent/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Nuit Du Hack CTF Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: French Keywords: i386 32 Bit Linux Executable Anti-Debugging Techniques: call eax, ptrace, code checksums and more We are given a gzipped tar archive that contains a 32 Bit Linux Executable: Running it: Superpowers as in root? If we run the binary in our (resettable VM) with sudo, the system reboots. Never run executables with unknown origin, especially with root :). If we open the binary with radare2, we also get some warnings as radare2 analyzes it: We also can't execute the binary in gdb-peda: If we analyze the binary with readelf, we see that something is off with the header: We create a 32 ELF with gcc for reference and compare their

## Concept

by polym This writeup is based on following writeups: French Keywords: i386 32 Bit Linux Executable Anti-Debugging Techniques: call eax, ptrace, code checksums and more We are given a gzipped tar archive that contains a 32 Bit Linux Executable: Running it: Superpowers as in root? If we run the binary in our (resettable VM) with sudo, the system reboots. Never run executables with unknown origin, especially with root :). If we open the binary with radare2, we also get some warnings as radare2 analyzes it: We also can't execute the binary in gdb-peda: If we analyze the binary with readelf, we see that something is off with the header: We create a 32 ELF with gcc for reference and compare their

## Objective

Reproduce the documented solution for Nuit du Hack Quals CTF 2015: Clark Kent and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

gdb, strings, file, radare2

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: French Keywords: i386 32 Bit Linux Executable Anti-Debugging Techniques: call eax, ptrace, code checksums and more We are given a gzipped tar archive that contains a 32 Bit Linux Executable: Running it: Superpowers as in root? If we run the binary in our (resettable VM) with sudo, the system reboots. Never run executables with unknown origin, especially with root :). If we open the binary with radare2, we also get some warnings as radare2 ana

```bash
tar xvf clark.tar.gz
Clark.txt
clark
file clark
clark: ELF 32-bit LSB  executable, Intel 80386, invalid version (SYSV), for GNU/Linux 2.6.24, dynamically linked (uses shared libs), corrupted section header size
```

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: French Keywords: i386 32 Bit Linux Executable Anti-Debugging Techniques: call eax, ptrace, code checksums and more We are given a gzipped tar archive that contains a 32 Bit Linux Executable: Running it: Superpowers as in root? If we run the binary in our (resettable VM) with sudo, the system reboots. Never run executables with unknown origin, especially with root :). If we open the binary with radare2, we also get some warnings as radare2 ana

```bash
./clark
Welcome to NDH2k15
Need supercow power!!!
Bye!
```

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: French Keywords: i386 32 Bit Linux Executable Anti-Debugging Techniques: call eax, ptrace, code checksums and more We are given a gzipped tar archive that contains a 32 Bit Linux Executable: Running it: Superpowers as in root? If we run the binary in our (resettable VM) with sudo, the system reboots. Never run executables with unknown origin, especially with root :). If we open the binary with radare2, we also get some warnings as radare2 ana

```bash
r2 ./clark
Warning: Cannot initialize section headers
Warning: Cannot initialize strings table
Warning: Cannot initialize dynamic strings
Warning: malformed file, relocation entry #5 is partially beyond the end of section 1.
[...]
[0x080483e0]>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `nuit-du-hack-ctf-quals-2015/reverse/clark-kent/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nuit-du-hack-ctf-quals-2015/reverse/clark-kent/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
