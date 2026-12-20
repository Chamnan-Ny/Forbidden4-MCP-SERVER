# TinyVM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-177B59583C0F6A10`
> Repository: sas-k1/ShaastraCTF-2026-Writeups
> Original path: Reverse_Engineering/TinyVM/Solution.md
> Source: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Reverse_Engineering/TinyVM/Solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge is intentionally lightweight in reverse engineering depth and focuses on basic binary inspection and execution flow.

## Concept

This challenge is intentionally lightweight in reverse engineering depth and focuses on basic binary inspection and execution flow.

## Objective

Add executable permissions to the binary: After this step, the binary can be run normally.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🔎 Step 2: Identify the File Type
- 🔐 Step 3: Grant Execute Permissions
- ▶️ Step 4: Execute the Binary
- 💻 Step 5: Run TinyVM with the Bytecode

## Tools

file

## Phases

### analysis: 🔎 Step 2: Identify the File Type

Check the type of the executable using the file command: Output: ELF 64-bit LSB executable Stripped Not executable by default

```bash
file tinyvm
```

### analysis: 🔐 Step 3: Grant Execute Permissions

Add executable permissions to the binary: After this step, the binary can be run normally.

```bash
chmod +x tinyvm
```

### analysis: ▶️ Step 4: Execute the Binary

Attempting to run tinyvm directly shows that it expects an argument:

```bash
./tinyvm
```

### analysis: 💻 Step 5: Run TinyVM with the Bytecode

Execute the program with program.bin as the argument: The custom virtual machine interprets the bytecode inside program.bin and directly prints the hidden message to standard output.

```bash
./tinyvm program.bin
```

**Expected:** output.

## Source

- Repository: `sas-k1/ShaastraCTF-2026-Writeups`
- Path: `Reverse_Engineering/TinyVM/Solution.md`
- Commit: `c83abbd18cb25454034d07b154e9591e37d5cf9f`
- URL: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Reverse_Engineering/TinyVM/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
