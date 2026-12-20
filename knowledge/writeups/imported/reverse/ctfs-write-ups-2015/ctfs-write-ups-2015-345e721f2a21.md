# Hackover CTF 2015: goto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBCCBDC384FDE52C`
> Repository: ctfs/write-ups-2015
> Original path: hackover-ctf-2015/reversing/goto/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackover-ctf-2015/reversing/goto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Hackover CTF 2015
**Difficulty:** 

## Description

by polym Keywords: x86-64 ELF Linux Executable Obfuscation We are given a gzipped tar Archive, which we extract using tar: We get an executable binary blob that we view using any Hexeditor of our choice (here: xxd) to see the following: Looks like the executable reads itself ($0 here is the program name itself), extracts a gzipped binary starting from the 74th Byte, runs the resulting executable and deletes itself afterwards. We can confirm that using binwalk: Since we want the resulting executable without it being deleted, we can reproduce the bash command to do so: Running it: Looks like we have to provide a password, most likely the flag. We open it with radare2: We can see a call to prin

## Concept

by polym Keywords: x86-64 ELF Linux Executable Obfuscation We are given a gzipped tar Archive, which we extract using tar: We get an executable binary blob that we view using any Hexeditor of our choice (here: xxd) to see the following: Looks like the executable reads itself ($0 here is the program name itself), extracts a gzipped binary starting from the 74th Byte, runs the resulting executable and deletes itself afterwards. We can confirm that using binwalk: Since we want the resulting executable without it being deleted, we can reproduce the bash command to do so: Running it: Looks like we have to provide a password, most likely the flag. We open it with radare2: We can see a call to prin

## Objective

Reproduce the documented solution for Hackover CTF 2015: goto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

gdb, file, binwalk, radare2

## Phases

### analysis: Write-up

by polym Keywords: x86-64 ELF Linux Executable Obfuscation We are given a gzipped tar Archive, which we extract using tar: We get an executable binary blob that we view using any Hexeditor of our choice (here: xxd) to see the following: Looks like the executable reads itself ($0 here is the program name itself), extracts a gzipped binary starting from the 74th Byte, runs the resulting executable and deletes itself afterwards. We can confirm that using binwalk: Since we want the resulting executa

```bash
file goto-03661d1a42ad20065ef6bfbe5a06287c.tgz
goto-03661d1a42ad20065ef6bfbe5a06287c.tgz: gzip compressed data, from Unix, last modified: Thu Oct 15 18:23:16 2015
tar xvf goto-03661d1a42ad20065ef6bfbe5a06287c.tgz
goto.bin
file goto.bin
goto.bin: data
ls -l goto.bin
-rwxr-xr-x 1 vbox vbox 2097 Okt 15  2015 goto.bin
```

**Expected:** $ xxd goto.bin 
0000000: 543d 743b 6361 7420 2430 207c 2074 6169  T=t;cat $0 | tai
0000010: 6c20 2d63 202b 3735 207c 2067 756e 7a69  l -c +75 | gunzi
0000020: 7020 2d20 3e20 2454 3b63 686d 6f64 202b  p - > $T;chmod +
0000030: 7820 2454 3b2e 2f24 543b 726d 202e 2f24  x $T;./$T;rm ./$
0000040: 543b 6578 6974 2030 3b0a 1f8b 0808 efae  T;exit 0;.......
[...]

### analysis: Write-up (command 2)

by polym Keywords: x86-64 ELF Linux Executable Obfuscation We are given a gzipped tar Archive, which we extract using tar: We get an executable binary blob that we view using any Hexeditor of our choice (here: xxd) to see the following: Looks like the executable reads itself ($0 here is the program name itself), extracts a gzipped binary starting from the 74th Byte, runs the resulting executable and deletes itself afterwards. We can confirm that using binwalk: Since we want the resulting executa

```bash
binwalk goto.bin
DECIMAL         HEX             DESCRIPTION
-------------------------------------------------------------------------------------------------------
74              0x4A            gzip compressed data, was "rvs", from Unix, last modified: Thu Oct 15 15:49:35 2015, max compression
```

**Expected:** $ xxd goto.bin 
0000000: 543d 743b 6361 7420 2430 207c 2074 6169  T=t;cat $0 | tai
0000010: 6c20 2d63 202b 3735 207c 2067 756e 7a69  l -c +75 | gunzi
0000020: 7020 2d20 3e20 2454 3b63 686d 6f64 202b  p - > $T;chmod +
0000030: 7820 2454 3b2e 2f24 543b 726d 202e 2f24  x $T;./$T;rm ./$
0000040: 543b 6578 6974 2030 3b0a 1f8b 0808 efae  T;exit 0;.......
[...]

### analysis: Write-up (command 3)

by polym Keywords: x86-64 ELF Linux Executable Obfuscation We are given a gzipped tar Archive, which we extract using tar: We get an executable binary blob that we view using any Hexeditor of our choice (here: xxd) to see the following: Looks like the executable reads itself ($0 here is the program name itself), extracts a gzipped binary starting from the 74th Byte, runs the resulting executable and deletes itself afterwards. We can confirm that using binwalk: Since we want the resulting executa

```bash
cat goto.bin | tail -c+75 | gunzip - > goto
file goto
goto: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), for GNU/Linux 2.6.24, dynamically linked (uses shared libs), stripped
```

**Expected:** $ xxd goto.bin 
0000000: 543d 743b 6361 7420 2430 207c 2074 6169  T=t;cat $0 | tai
0000010: 6c20 2d63 202b 3735 207c 2067 756e 7a69  l -c +75 | gunzi
0000020: 7020 2d20 3e20 2454 3b63 686d 6f64 202b  p - > $T;chmod +
0000030: 7820 2454 3b2e 2f24 543b 726d 202e 2f24  x $T;./$T;rm ./$
0000040: 543b 6578 6974 2030 3b0a 1f8b 0808 efae  T;exit 0;.......
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hackover-ctf-2015/reversing/goto/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackover-ctf-2015/reversing/goto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
