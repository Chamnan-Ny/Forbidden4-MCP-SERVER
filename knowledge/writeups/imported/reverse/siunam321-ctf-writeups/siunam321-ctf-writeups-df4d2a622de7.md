# Xoxor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79EB9CD772267FC7`
> Repository: siunam321/CTF-Writeups
> Original path: PwnMe-2023-8-bits/Reverse/Xoxor/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Reverse/Xoxor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** PwnMe 2023 8 Bits
**Difficulty:** 

## Description

230 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

230 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Xoxor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, strings, file, ghidra

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:09(HKT)]
└> file xoxor
xoxor: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=3570981d58a4391cef708c82da49d36aa043ee90, for GNU/Linux 3.2.0, stripped
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:11(HKT)]
└> chmod +x xoxor
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:14(HKT)]
└> ./xoxor
Hello! In order to access the shopping panel, please insert the password and do not cheat this time:
idk
Please excuse us, only authorized persons can access this panel.
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:16:22(HKT)]
└> ghidra
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PwnMe-2023-8-bits/Reverse/Xoxor/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Reverse/Xoxor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
