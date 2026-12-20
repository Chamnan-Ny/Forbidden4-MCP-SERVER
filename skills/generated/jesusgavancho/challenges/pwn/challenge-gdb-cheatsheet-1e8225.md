---
id: challenge-gdb-cheatsheet-1e8225
name: gdb cheatsheet
description: It's recommended to use enhanced version of GDB such as GEF. These have some extended features.
category: pwn
triggers: [gdb cheatsheet, general, unknown, gdb, cheatsheet]
tools: [gdb]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-6a05885d56ec
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# gdb cheatsheet

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-6a05885d56ec.json` (`TECH-9B5EB038076838C9`)
**Source validation:** `imported`

## When to use

- gdb cheatsheet
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
chmod +x ./example
gdb ./example
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
# List functions.
info functions
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
# Set a breakpoint at a specified line number, function, or address.
break main
b main
break *0x12345678
# Add a breakpoint to the relative address position from the main function.
b *main+25

# Information about breakpoints
info breakpoints
i breakpoints
i b

# Delete all breakpoints
delete breakpoints
d breakpoints
# Delete the specified breakpoint
delete 
delete 1
d 1
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
# Start the program
run
r

# Continue until the next breakpoint or the end
continue
c

# Execute the next line of code but do not enter any function calls on that line.
next
n

# Execute the next line of code
step
s

# Jump to specific address
j *0x01234
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
# Switch the syntax
set disassembly-flavor att
set disassembly-flavor intel

# Disassemble the main function
disass main
```

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
# Print value of expression at specific address
p 0x01234

# Examine the memory as specific address as addresses
x/a 0x01234
# Examine the memory at specific address as 10 characters
x/10c 0x01234
# Examine the memory as specific address as string
x/s 0x01234
# Examine
x/g 0x01234

# Display information of registers
info registers
i r
# Display information of the stack frame
i f

# Display current Program Counter
info registers pc
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
