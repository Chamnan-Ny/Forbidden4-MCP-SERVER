# Gatekeeper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E3294B70FC945BF`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Reverse Engineering/gatekeeper.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Reverse%20Engineering/gatekeeper.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

What’s behind the numeric gate? You only get access if you enter the right kind of number. The challenge provides a compiled binary and a remote service.

## Concept

Running the program prompts for a numeric code: To understand the program logic, the binary can be analyzed using GDB. Inspecting the assembly reveals several important checks.

## Objective

Reproduce the documented solution for Gatekeeper and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Program Logic
- Validation Conditions

## Tools

netcat, gdb, strings

## Phases

### analysis: Initial Analysis

Running the program prompts for a numeric code: To understand the program logic, the binary can be analyzed using GDB. Inspecting the assembly reveals several important checks.

Documented artifact:
Enter a numeric code (must be > 999):

**Expected:** reveals several important checks.

### analysis: Initial Analysis (command 2)

Running the program prompts for a numeric code: To understand the program logic, the binary can be analyzed using GDB. Inspecting the assembly reveals several important checks.

```bash
gdb gatekeeper
disassemble main
```

**Expected:** reveals several important checks.

### analysis: Program Logic

From the disassembly, the program performs the following steps: 1. Reads user input as a string 2. Calculates the length of the input 3. Checks whether the input is: a valid decimal number, or a valid hexadecimal number If the input is decimal, the program converts it using: If the input is hexadecimal, the program converts it using:

Documented artifact:
strtol(..., base=16)

**Expected:** atoi()

### analysis: Validation Conditions

The program then checks two conditions: It also checks the length of the input string: This creates an interesting constraint.

Documented artifact:
value > 999
value <= 9999

### analysis: Validation Conditions (command 2)

The program then checks two conditions: It also checks the length of the input string: This creates an interesting constraint.

Documented artifact:
length == 3

### exploitation: Bypassing the Constraint

A three-digit decimal number cannot be greater than 999, so decimal input cannot satisfy the condition. However, hexadecimal numbers can. Example: Hexadecimal 0x3e8 equals: This satisfies both conditions:

Documented artifact:
length = 3
value = 1000 (> 999)

**Expected:** 3e8
...
1000

### exploitation: Exploit

Connect to the remote service: Enter: The program returns an obfuscated flag. The output contains repeated filler strings that must be removed and then reversed to reveal the final flag.

```bash
nc green-hill.picoctf.net 50874
```

**Expected:** 3e8

## Lessons Learned

- Reverse engineering reveals hidden program logic
- String length checks can interact unexpectedly with numeric validation
- Hexadecimal input can bypass decimal constraints
- GDB is extremely useful for analyzing compiled binaries

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Reverse Engineering/gatekeeper.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Reverse%20Engineering/gatekeeper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
