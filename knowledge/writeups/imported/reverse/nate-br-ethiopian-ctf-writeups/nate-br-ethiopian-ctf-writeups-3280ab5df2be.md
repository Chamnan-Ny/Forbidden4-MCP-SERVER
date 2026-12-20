# Adwa CTF — Backward

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DE06F9D9C23689D`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/reverse/Adwa CTF — Backward.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/reverse/Adwa%20CTF%20—%20Backward.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

The challenge (ወደ ኋላ 🧑🦯, "Backward") provides a Linux binary named ifmphuulwdhhguefhdgo. Although listed under the Web category on ADWA CTF, the solve is pure binary analysis: find the hidden subscription key, unlock the calculator, and enter the expression from the hint. Flag: [REDACTED]

## Concept

The challenge (ወደ ኋላ 🧑🦯, "Backward") provides a Linux binary named ifmphuulwdhhguefhdgo. Although listed under the Web category on ADWA CTF, the solve is pure binary analysis: find the hidden subscription key, unlock the calculator, and enter the expression from the hint. Flag: [REDACTED]

## Objective

Reproduce the documented solution for Adwa CTF — Backward and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, objdump, strings, file

## Phases

### recon: Reconnaissance

Identify the file type: Expected output: This confirms it is a Linux executable program.

```bash
file ifmphuulwdhhguefhdgo
```

**Expected:** ELF 64-bit LSB executable ... dynamically linked ...

### exploitation: Solution

1. Run the program Output: Entering anything (e.g. test) yields: 2. Find the subscription key with strings Relevant strings from the output: 809-889-345 is the only string that looks like a password or key — the rest are messages and format codes. 3. Unlock the calculator At the Enter subscription key to continue: prompt, type 809-889-345 and press Enter: 4. Enter the expression from the hint The hint says the teacher asked to calculate 3 + 4. Type exactly — spaces around the + are required: The

```bash
chmod +x ifmphuulwdhhguefhdgo
./ifmphuulwdhhguefhdgo
```

**Expected:** Welcome to CxC Calculator!
Enter subscription key to continue:
...
Invalid subscription key. Access Denied.
...
Access Granted! Starting Calculator...
Enter expression (e.g., 4 + 5):
...
3 + 4
...
[REDACTED]

### exploitation: Solution (command 2)

1. Run the program Output: Entering anything (e.g. test) yields: 2. Find the subscription key with strings Relevant strings from the output: 809-889-345 is the only string that looks like a password or key — the rest are messages and format codes. 3. Unlock the calculator At the Enter subscription key to continue: prompt, type 809-889-345 and press Enter: 4. Enter the expression from the hint The hint says the teacher asked to calculate 3 + 4. Type exactly — spaces around the + are required: The

```bash
strings ifmphuulwdhhguefhdgo
```

**Expected:** Welcome to CxC Calculator!
Enter subscription key to continue:
...
Invalid subscription key. Access Denied.
...
Access Granted! Starting Calculator...
Enter expression (e.g., 4 + 5):
...
3 + 4
...
[REDACTED]

### exploitation: Solution (command 3)

1. Run the program Output: Entering anything (e.g. test) yields: 2. Find the subscription key with strings Relevant strings from the output: 809-889-345 is the only string that looks like a password or key — the rest are messages and format codes. 3. Unlock the calculator At the Enter subscription key to continue: prompt, type 809-889-345 and press Enter: 4. Enter the expression from the hint The hint says the teacher asked to calculate 3 + 4. Type exactly — spaces around the + are required: The

Documented artifact:
Welcome to CxC Calculator!
Enter subscription key to continue:
%49s
Access Granted! Starting Calculator...
Enter expression (e.g., 4 + 5):
%d %c %d
Result: %d
Error: Divide by zero
Invalid operator
Invalid subscription key. Access Denied.
809-889-345    <--- THIS IS THE KEY!

**Expected:** Welcome to CxC Calculator!
Enter subscription key to continue:
...
Invalid subscription key. Access Denied.
...
Access Granted! Starting Calculator...
Enter expression (e.g., 4 + 5):
...
3 + 4
...
[REDACTED]

### flag_recovery: Bonus: How the Flag Was Hidden

The flag was not stored as plain text in the binary. Instead, the author converted each letter of the flag to a byte and XOR'd it with 0x55: 'C' (letter) = 0x43 (in hex) 0x43 XOR 0x55 = 0x16 So 0x16 was stored in the binary instead of 'C'. When the program sees a correct 3 + 4 expression, it reverses the XOR for every character: How this was discovered: disassembling the binary shows: In the assembly code there is a loop that runs 0x14 (20) times, reads a byte from memory, XORs it with 0x55, sto

Documented artifact:
0x16 XOR 0x55 = 0x43 = 'C'

**Expected:** shows: In the assembly code there is a loop that runs 0x14 (20) times, reads a byte from memory, XORs it with 0x55, stores the result in a buffer, and prints it.

### flag_recovery: Bonus: How the Flag Was Hidden (command 2)

The flag was not stored as plain text in the binary. Instead, the author converted each letter of the flag to a byte and XOR'd it with 0x55: 'C' (letter) = 0x43 (in hex) 0x43 XOR 0x55 = 0x16 So 0x16 was stored in the binary instead of 'C'. When the program sees a correct 3 + 4 expression, it reverses the XOR for every character: How this was discovered: disassembling the binary shows: In the assembly code there is a loop that runs 0x14 (20) times, reads a byte from memory, XORs it with 0x55, sto

```bash
objdump -d ifmphuulwdhhguefhdgo
```

**Expected:** shows: In the assembly code there is a loop that runs 0x14 (20) times, reads a byte from memory, XORs it with 0x55, stores the result in a buffer, and prints it.

## Lessons Learned

- strings is the fastest way to spot embedded keys, passwords, and flag fragments in a binary.
- A hardcoded secret in a binary is trivially recoverable; obfuscation such as XOR is only a speed bump.
- When a challenge provides a hint about input, the hint is often the exact input the program expects.
- objdump -d plus a small script can automate recovery of XOR-obfuscated data.
- This is a sibling binary challenge to [[Adwa CTF — CrackMe]] — same CTF, same author, same strings-first approach.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/reverse/Adwa CTF — Backward.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/reverse/Adwa%20CTF%20—%20Backward.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
