# CrackMe2 — ELF Binary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42C1376B08CD4FE8`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/reverse/CrackMe2 — ELF Binary.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/CrackMe2%20—%20ELF%20Binary.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BunaByte
**Difficulty:** 

## Description

The medium-difficulty follow-up to [[CrackMe1 — ELF Binary]]. Instead of a single password check, this crackme validates a username/serial pair: a deterministic algorithm derives the expected serial from the username, and the flag is constructed at runtime from stack-encoded bytes. The binary is not stripped, so function names do most of the work. Files: crackme2.zip → crackme2 (ELF 64-bit, not stripped, with debug info)

## Concept

The medium-difficulty follow-up to [[CrackMe1 — ELF Binary]]. Instead of a single password check, this crackme validates a username/serial pair: a deterministic algorithm derives the expected serial from the username, and the flag is constructed at runtime from stack-encoded bytes. The binary is not stripped, so function names do most of the work. Files: crackme2.zip → crackme2 (ELF 64-bit, not stripped, with debug info)

## Objective

Reproduce the documented solution for CrackMe2 — ELF Binary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract and Identify the Binary
- 2. Extract Strings
- 3. Disassemble the Binary
- 5. Analyze the `generateSerial` Function

## Tools

objdump, strings, file

## Phases

### analysis: 1. Extract and Identify the Binary

Same as CrackMe1: a 64-bit C++ binary with debug symbols. The source file reference is crackme2.cpp.

```bash
unzip crackme2.zip -d crackme2
file crackme2/crackme2
crackme2/crackme2: ELF 64-bit LSB pie executable, x86-64, version 1
(SYSV), dynamically linked, with debug_info, not stripped
```

### exfiltration: 2. Extract Strings

Key strings found: This is a serial validation crackme: enter a username and a serial; the program checks whether the serial is correct for that username.

```bash
strings crackme2/crackme2
```

**Expected:** [Prompts]
"===BunaByte CrackMe Medium Challenge==="
"Username: "
"Too short."
"Serial: "
"[+] Access Granted!"
"[-] Access Denied!"

[Function Names (from debug symbols)]
"generateSerial"   -- generates expected serial from username
"getFlag"          -- produces the flag string
"username"         -- variable name

### analysis: 3. Disassemble the Binary

Three key functions to analyze: 1. _Z7getFlagB5cxx11v (getFlag) at 0x2209 2. _Z14generateSerial... (generateSerial) at 0x22f1 3. main at 0x24f1

```bash
objdump -d crackme2/crackme2
```

### analysis: 5. Analyze the `generateSerial` Function

generateSerial takes a username and produces the expected serial. For each character c at index i in the username: After the loop, append: char = (length * 7) % 26 + 'A' username[0] username[length-1] Example for username "admin":

Documented artifact:
temp = (ord(c) * (i + 1) + 0x42) // 2
val = temp % 62

Character mapping:
  0-25:   val + 'A'   (A-Z)
  26-51:  val + 'a'   (a-z)
  52-61:  val - 4     (0-9)

### analysis: 5. Analyze the `generateSerial` Function (command 2)

generateSerial takes a username and produces the expected serial. For each character c at index i in the username: After the loop, append: char = (length * 7) % 26 + 'A' username[0] username[length-1] Example for username "admin":

Documented artifact:
a(97)*1=97+66=163//2=81%62=19 -> T
d(100)*2=200+66=266//2=133%62=9 -> J
m(109)*3=327+66=393//2=196%62=10 -> K
i(105)*4=420+66=486//2=243%62=57 -> 5
n(110)*5=550+66=616//2=308%62=34 -> 8
length=5: (5*7)%26=35%26=9 -> J
First char: a
Last char: n
Serial: TJK58Jan

### analysis: 7. Run the Binary (Optional Verification)

For username "admin" with serial "TJK58Jan": Note: due to how getline handles piped input, the binary may not process both lines correctly in a non-interactive shell. The flag can be obtained directly from the getFlag analysis without running the binary at all.

```bash
echo -e "admin\nTJK58Jan" | ./crackme2
```

## Lessons Learned

- Serial validation — the program derives the serial from the username with a deterministic algorithm, then compares it to user input.
- Runtime flag construction — the flag is not stored as a plaintext string; it is 25 bytes of stack-encoded data decoded at runtime via XOR with 0x42.
- Symbol analysis — because the binary is not stripped, names like getFlag and generateSerial reveal the program's structure immediately.
- Single-byte XOR — the flag uses a simple XOR cipher with key 0x42 — the same key as [[XOR Protector — Single Byte XOR]] and the same technique as [[CrackMe1 — ELF Binary]] (key 0x17).
- Shortest path to the flag — you never need to fully understand the serial algorithm: getFlag() is self-contained and its encoding is straightforward, so the flag can be decoded straight from the disassembly. You just need to reach the "Access Granted" branch — or skip running the binary entirely.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/reverse/CrackMe2 — ELF Binary.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/CrackMe2%20—%20ELF%20Binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
