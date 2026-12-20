# VaultCheck

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-874E5159D222A65D`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: rev/vaultcheck/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/vaultcheck/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The vault has a password. The vault has an opinion about debuggers. nc 4448 Attachment: vaultcheck (stripped binary)

## Concept

ptrace(PTRACE_TRACEME) anti-debug technique and bypass methods Stack-based bytecode VM architecture reversal XOR-encoded bytecode with a secondary-obfuscated key XOR-encoded strings in .rodata Systematic bytecode disassembly to recover expected values Inverting XOR/ADD/SUB to reconstruct the plaintext input Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for VaultCheck and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Check in a debugger
- Step 2 — Find the Anti-Debug
- Bypass
- Bypass (command 2)

## Tools

netcat, python, pwntools, gdb, strings, ghidra, ltrace, strace

## Phases

### analysis: Check in a debugger

Even with the correct password, the binary says denied when traced. This is the first clue: there is an anti-debug mechanism.

```bash
echo "<REDACTED_FLAG>" | gdb -q ./vaultcheck -ex run
...
Access denied.
```

### analysis: Step 2 — Find the Anti-Debug

Open the binary in Ghidra. Look at the entry function (usually FUN_004011XX after startup stubs). Near the top you'll see a call to ptrace: ptrace(PTRACE_TRACEME) returns -1 when the process is already being traced (strace, gdb, ltrace). When triggered, every byte of the VM decryption key is flipped with 0xFF → bytecode decodes to garbage → check always fails silently.

```c
long lVar1 = ptrace(PTRACE_TRACEME, 0, 0, 0);
// ... later ...
if (lVar1 == -1) {
    for (int i = 0; i < 16; i++)
        key[i] ^= 0xFF;
}
```

**Expected:** returns -1 when the process is already being traced (strace, gdb, ltrace).

**Fallback:** When triggered, every byte of the VM decryption key is flipped with 0xFF → bytecode decodes to garbage → check always fails silently.

### exploitation: Bypass

Option A — patch the branch: In Ghidra or a hex editor, find the JNZ / JNE after the ptrace return value comparison and change it to a JMP (unconditional) that skips the corruption block. Or NOP out the JNE. Option B — LD_PRELOAD hook: Option C — gdb override:

```c
// ptrace_hook.c
long ptrace(enum __ptrace_request r, ...) { return 0; }
// gcc -shared -fPIC -o hook.so ptrace_hook.c
// LD_PRELOAD=./hook.so ./vaultcheck
```

**Expected:** return value comparison and change it to a JMP (unconditional) that skips the corruption block.

### exploitation: Bypass (command 2)

Option A — patch the branch: In Ghidra or a hex editor, find the JNZ / JNE after the ptrace return value comparison and change it to a JMP (unconditional) that skips the corruption block. Or NOP out the JNE. Option B — LD_PRELOAD hook: Option C — gdb override:

Documented artifact:
(gdb) catch syscall ptrace
(gdb) run
(gdb) set $rax = 0
(gdb) continue

**Expected:** return value comparison and change it to a JMP (unconditional) that skips the corruption block.

### exploitation: Step 4 — Extract and Decrypt the Bytecode

Dump the arrays from the binary (Ghidra: select array → "Copy Special" → Byte String, or via Python + pwntools):

```python
from pwn import *

elf = ELF('./vaultcheck')

# Locate key_enc (16 bytes) and bc_enc (264 bytes) by their content
# or by following references in the decompiler.
# Addresses will vary — use Ghidra cross-references to find them.

KEY_MASK = 0xca
key_enc = elf.read(KEY_ENC_ADDR, 16)
bc_enc  = elf.read(BC_ENC_ADDR,  264)

key = bytes([b ^ KEY_MASK for b in key_enc])
bc  = bytes([bc_enc[i] ^ key[i % 16] for i in range(264)])
print(bc.hex())
```

### analysis: Step 5 — Disassemble the Bytecode

Write a simple disassembler: The output starts:

```python
OP = {0x01:'PUSH', 0x02:'LOAD', 0x03:'XOR', 0x04:'ADD',
      0x09:'SUB',  0x05:'EQ',   0x06:'AND', 0x08:'HALT'}

ip = 0
while ip < len(bc):
    op = bc[ip]; ip += 1
    name = OP.get(op, f'?{op:02x}')
    if op in (0x01, 0x02):          # one-byte argument
        arg = bc[ip]; ip += 1
        print(f"  {name}  <REDACTED_FLAG>")
    else:
        print(f"  {name}")
```

### analysis: Step 5 — Disassemble the Bytecode (command 2)

Write a simple disassembler: The output starts:

Documented artifact:
PUSH  0x01          ; initial success bit
  LOAD  0x00          ; input[0] ('C')
  PUSH  0x1f          ; key = (0*17+31)=31
  XOR                 ; input[0] ^ 31
  PUSH  0x54          ; expected = 'C'^31 = 84
  EQ
  AND
  LOAD  0x01          ; input[1] ('H')
  PUSH  0x14          ; key = (1*13+7)=20
  ADD                 ; (input[1]+20)&0xff
  PUSH  0x5c          ; expected = ('H'+20)&0xff = 92
  EQ
  AND
  ...
  HALT

### flag_recovery: Step 6 — Recover the Flag

The bytecode encodes three alternating check patterns: where k is the first PUSH argument and exp is the second PUSH. Recovery script: Output: <REDACTED_FLAG>

```python
flag = []
i = 2   # skip initial PUSH 0x01
idx = 0
while bc[i] != 0x08:   # until HALT
    assert bc[i] == 0x02            # LOAD
    assert bc[i+2] == 0x01          # PUSH (key)
    k   = bc[i+3]
    op  = bc[i+4]                   # XOR/ADD/SUB
    exp = bc[i+6]                   # expected

    if op == 0x03:   # XOR
        c = exp ^ k
    elif op == 0x04: # ADD
        c = (exp - k) & 0xFF
    elif op == 0x09: # SUB
        c = (exp + k) & 0xFF

    flag.append(chr(c))
    i += 9              # each check block is 9 bytes
    idx += 1

print(''.join(flag))
```

### analysis: Step 7 — Run

(Without debugger — anti-debug must be patched or bypassed first.)

```bash
echo "<REDACTED_FLAG>" | ./vaultcheck
Password: <REDACTED_SECRET> granted.
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `rev/vaultcheck/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/vaultcheck/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
