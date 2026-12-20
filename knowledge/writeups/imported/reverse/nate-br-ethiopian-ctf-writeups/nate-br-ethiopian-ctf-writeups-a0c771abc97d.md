# CrackMe1 — ELF Binary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B1CE4D5219447AA`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/reverse/CrackMe1 — ELF Binary.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/CrackMe1%20—%20ELF%20Binary.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BunaByte
**Difficulty:** 

## Description

A beginner-level BunaByte crackme shipped as a zip archive containing a single 64-bit ELF binary. The program asks for a password; the correct password unlocks an XOR-encrypted flag. Nothing is stripped, so the entire validation logic is readable from symbols, strings, and a quick disassembly. Files: crackme1.zip → crackme1 (ELF 64-bit, not stripped, with debug info)

## Concept

A beginner-level BunaByte crackme shipped as a zip archive containing a single 64-bit ELF binary. The program asks for a password; the correct password unlocks an XOR-encrypted flag. Nothing is stripped, so the entire validation logic is readable from symbols, strings, and a quick disassembly. Files: crackme1.zip → crackme1 (ELF 64-bit, not stripped, with debug info)

## Objective

Reproduce the documented solution for CrackMe1 — ELF Binary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract the Challenge Files
- 2. Identify the Binary
- 2. Identify the Binary (command 2)
- 3. Extract Strings from the Binary

## Tools

objdump, strings, file

## Phases

### exfiltration: 1. Extract the Challenge Files

The extracted archive contains a single binary: crackme1.

```bash
unzip -o crackme1.zip -d crackme1
Archive: crackme1.zip
  inflating: crackme1/crackme1
```

### analysis: 2. Identify the Binary

Output: Key observations: 64-bit ELF binary (Linux) Dynamically linked (uses libc/libstdc++) NOT stripped — symbols are available for analysis Compiled with GCC 15.2.0, C++17, debug symbols (-g -O0) Source file reference: crackme1.cpp Because the binary is not stripped, symbol names reveal the program's structure without having to reverse anonymous functions.

```bash
file crackme1/crackme1
```

**Expected:** Output: Key observations: 64-bit ELF binary (Linux) Dynamically linked (uses libc/libstdc++) NOT stripped — symbols are available for analysis Compiled with GCC 15.

### analysis: 2. Identify the Binary (command 2)

Output: Key observations: 64-bit ELF binary (Linux) Dynamically linked (uses libc/libstdc++) NOT stripped — symbols are available for analysis Compiled with GCC 15.2.0, C++17, debug symbols (-g -O0) Source file reference: crackme1.cpp Because the binary is not stripped, symbol names reveal the program's structure without having to reverse anonymous functions.

Documented artifact:
crackme1/crackme1: ELF 64-bit LSB pie executable, x86-64, version 1
(SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2,
BuildID[sha1]=9dd5c7b41011100514165997382d0d7a6a42d8d9,
for GNU/Linux 3.2.0, with debug_info, not stripped

**Expected:** Output: Key observations: 64-bit ELF binary (Linux) Dynamically linked (uses libc/libstdc++) NOT stripped — symbols are available for analysis Compiled with GCC 15.

### exfiltration: 3. Extract Strings from the Binary

Key strings found: At this point the hypothesis is strong: the program base64-encodes the user input and compares it to a hardcoded value, and the flag is XOR-encrypted.

```bash
strings crackme1/crackme1
```

**Expected:** [Prompts and Messages]
"=== Welcome to Bunabyte Easy CrackMe Challenge==="
"Enter the password to access internal systems: "
"Correct password! Access granted."
"Incorrect password! Access denied."

[Encoded/Encrypted Data]
"U3VwZXJTZWNyZXRQYSQkdzByZA=="      <-- base64 string
"uulte#t|z$H&dHy'cHd'Hr#dnj"        <-- XOR-encrypted flag

[Variable Names / Symbols]
"correct_encoded"    (debug info for the expected base64 value)
"flag_encoded"       (debug info for the encrypted flag)
"input_encoded"      (debug info for user input after encoding)
"real_flag"          (debug info for the decrypted flag)

[Function Reference]
"base64_encode"      <-- the program uses base64 encoding

[Base64 Alphabet]
"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

### exploitation: 4. Decode the Base64 String

This is the expected password. Whatever the user types is base64-encoded and compared against the hardcoded base64 string.

```bash
echo "U3VwZXJTZWNyZXRQYSQkdzByZA==" | base64 -d
SuperSecretPa$$w0rd
```

### analysis: 5. Verify by Running the Binary

Output: Flag obtained.

```bash
echo "SuperSecretPa$$w0rd" | ./crackme1
```

**Expected:** Output: Flag obtained.

### analysis: 5. Verify by Running the Binary (command 2)

Output: Flag obtained.

Documented artifact:
=== Welcome to Bunabyte Easy CrackMe Challenge===
Enter the password to access internal systems: Correct password! Access granted.
Flag: [REDACTED]

**Expected:** Output: Flag obtained.

### analysis: 6. Analyze the Disassembly (Deep Dive)

main() function at address 0x2412 1. Print welcome message — loads the addresses of the welcome strings and outputs them via std::cout (operator<< calls). 2. Read user input — std::getline(std::cin, input) reads the password from stdin, storing it in a std::string at [rbp-0x70]. 3. Base64-encode the input — calls base64_encode(input) at address 0x2209: Uses the standard base64 alphabet: ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/ Standard base64 implementation: reads 3 bytes

```bash
objdump -d crackme1/crackme1
```

**Expected:** outputs them via std::cout (operator<< calls).

### analysis: 6. Analyze the Disassembly (Deep Dive) (command 2)

main() function at address 0x2412 1. Print welcome message — loads the addresses of the welcome strings and outputs them via std::cout (operator<< calls). 2. Read user input — std::getline(std::cin, input) reads the password from stdin, storing it in a std::string at [rbp-0x70]. 3. Base64-encode the input — calls base64_encode(input) at address 0x2209: Uses the standard base64 alphabet: ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/ Standard base64 implementation: reads 3 bytes

Documented artifact:
flag_encoded:  u  u  l  t  e  #  t  |  z  $  H  &  d  H  y  '
XOR 0x17:      b  b  {  c  r  4  c  k  m  3  _  1  s  _  n  0
flag_encoded:  c  H  d  '  H  r  #  d  n  j
XOR 0x17:      t  _  s  0  _  e  4  s  y  }

Full flag: [REDACTED]

**Expected:** outputs them via std::cout (operator<< calls).

## Lessons Learned

- String extraction — hardcoded values are findable with strings; no disassembly was needed to recover the password.
- Base64 recognition — the == padding and the trailing = alphabet string are dead giveaways; decoding the hardcoded blob yields the plaintext password.
- ELF binary analysis — file output (PIE, dynamically linked, not stripped, debug info) tells you how much effort static analysis will take.
- Single-byte XOR — the flag is protected by a trivial XOR cipher with key 0x17, visible directly in the disassembly as xor $0x17,%eax.
- Disassembly as verification — the objdump walk-through confirms the strings-based hypothesis instead of guessing.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/reverse/CrackMe1 — ELF Binary.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/CrackMe1%20—%20ELF%20Binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
