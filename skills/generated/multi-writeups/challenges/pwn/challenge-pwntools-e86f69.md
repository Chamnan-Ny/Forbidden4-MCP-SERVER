---
id: challenge-pwntools-e86f69
name: PwnTools
description: Get opcodes from line or file. Can select: output type (raw,hex,string,elf) output file context (16,32,64,linux,windows...) avoid bytes (new lines, null, a list) select encoder debug shellcode using gdb run the output
category: pwn
triggers: [pwntools, shellcode, unknown]
tools: [python, pwntools, gdb, checksec, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-fb6b00a16471
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PwnTools

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-fb6b00a16471.json` (`TECH-6D00726588857D91`)
**Source validation:** `imported`

## When to use

- PwnTools
- shellcode
- Unknown

## Steps

### 1. Pwn asm

Get opcodes from line or file. Can select: output type (raw,hex,string,elf) output file context (16,32,64,linux,windows...) avoid bytes (new lines, null, a list) select encoder debug shellcode using gdb run the output Documented artifact: pwn asm "jmp esp" pwn asm -i

**Expected:** output type (raw,hex,string,elf) output file context (16,32,64,linux,windows.

### 2. **Pwn checksec**

Checksec script Documented artifact: pwn checksec

### 3. Pwn cyclic

Get a pattern Can select: The used alphabet (lowercase chars by default) Length of uniq pattern (default 4) context (16,32,64,linux,windows...) Take the offset (-l)

**Expected:** pwn cyclic 3000 pwn cyclic -l faad

### 4. Pwn debug

Attach GDB to a process Can select: By executable, by name or by pid context (16,32,64,linux,windows...) gdbscript to execute sysrootpath

**Expected:** pwn debug --exec /bin/bash pwn debug --pid 1234 pwn debug --process bash

### 5. Pwn disablenx

Disable nx of a binary Documented artifact: pwn disablenx

### 6. Pwn disasm

Disas hex opcodes Can select: context (16,32,64,linux,windows...) base addres color(default)/no color

**Expected:** pwn disasm ffe4

### 7. Pwn elfdiff

Print differences between 2 fiels Documented artifact: pwn elfdiff

### 8. Pwn hex

Get hexadecimal representation

```bash
pwn hex hola #Get hex of "hola" ascii
```

### 9. Pwn phd

Get hexdump Can select: Number of bytes to show Number of bytes per line highlight byte Skip bytes at beginning Documented artifact: pwn phd

### 10. Pwn shellcraft

Get shellcodes Can select: shellcode and arguments for the shellcode Out file output format debug (attach dbg to shellcode) before (debug trap before code) after avoid using opcodes (default: not null and new line) Run the shellcode Color/no color list syscalls list possible shellcodes Generate ELF as a shared library Documented artifact: pwn shellcraft -l #List shellcodes pwn shellcraft -l amd #Shellcode with amd in the name pwn shellcraft -f hex amd64.linux.sh #Create in C and run pwn shellcraft -r amd64.linux.sh #Run to test. Get shell pwn shellcraft .r amd64.linux.bindsh 9095 #Bind SH to port

### 11. Pwn template

Get a python template Can select: host, port, user, pass, path and quiet

**Expected:** pwn template

### 12. Pwn unhex

From hex to string

**Expected:** pwn unhex 686f6c61

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
