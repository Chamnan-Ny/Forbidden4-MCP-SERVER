---
id: challenge-rizin-cheatsheet-2acd33
name: rizin cheatsheet
description: Cutter is a GUI tool for reverse engineering powered by Rizin. It can also have a decompiler, so it’s recommended to use it first. To use the Ghidra decompiler, install the package.
category: pwn
triggers: [rizin cheatsheet, buffer_overflow, unknown, rizin, cheatsheet]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-bf7fc399fdbf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# rizin cheatsheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-bf7fc399fdbf.json` (`TECH-226E3949624D4194`)
**Source validation:** `imported`

## When to use

- rizin cheatsheet
- buffer_overflow
- Unknown

## Steps

### 1. *Using Cutter

Cutter is a GUI tool for reverse engineering powered by Rizin. It can also have a decompiler, so it’s recommended to use it first. To use the Ghidra decompiler, install the package.

```bash
cutter
```

### 2. *Using Cutter (command 2)

Cutter is a GUI tool for reverse engineering powered by Rizin. It can also have a decompiler, so it’s recommended to use it first. To use the Ghidra decompiler, install the package.

```bash
sudo apt install rizin-plugin-ghidra
# or
sudo apt install rz-ghidra
```

### 3. Analyze

Analyze the program after starting the debugger.

```bash
# Analyze all calls
aaa

# Analyze function
af
# List all functions
afl
afl | grep main
# Show address of current function
afo
```

### 4. Visual Mode

You can enter visual mode for more intuitive operation. Below is a list of basic commands:

```bash
v

# Visual Debugger Mode
Vpp
```

### 5. Visual Mode (command 2)

You can enter visual mode for more intuitive operation. Below is a list of basic commands:

```bash
# Toggle print mode
p
# or
P

# Step
s

# Toggle cursor mode
c

# Exit
q

# Enable regular rizin commands
:
```

### 6. Print

To decompile functions, we need to Ghidra decompiler so first we need to install the ghidra plugin. Then below are commands for decompiling.

```bash
# Disassemble at current address
pd
# Disassemble 10 instructions at current address
pd 10
# Disassemble all possible opcodes at current address
pda
# Disassemble all possible opcodes 10 instructions at current address
pda 10
# Disassemble at the given function
pd @ main
pd 20 @ main

# Disassemble a function at current address
pdf
# Disassemble at given address
pdf @ 0x401005
# Disassemble the main function
pdf @ main

# Print string
ps @ 0x2100
# Print zero-terminated string
psz @0x2100

# Show 200 hex bytes
px 200
# Show hex bytes at given register
px @ eip
px @ esp
```

### 7. Print (command 2)

To decompile functions, we need to Ghidra decompiler so first we need to install the ghidra plugin. Then below are commands for decompiling.

```bash
sudo apt install rizin-plugin-ghidra
```

### 8. Print (command 3)

To decompile functions, we need to Ghidra decompiler so first we need to install the ghidra plugin. Then below are commands for decompiling.

```bash
# Decompile the "main" function
pdg @ main
```

### 9. Write

We need to add '-w' option when the debugger starts.

```bash
# Write string
w Hello World\n @ 0x2100

# Write opcodes at given address
wa 'mov eax, 1' @ 0x2100
wa 'mov byte [rbp-0x1], 0x61' @ 0x2100
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
