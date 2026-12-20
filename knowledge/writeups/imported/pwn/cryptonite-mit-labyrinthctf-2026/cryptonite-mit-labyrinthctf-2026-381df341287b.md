# 26. Return of Icarus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44B5B1A97839B3A0`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 26_Return_of_Icarus/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/26_Return_of_Icarus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

You manage to pass the Sphinx's trial and as promised, it leads you to the real Minotaur. You managed to fend off its illusion before. Do you have what it takes to defeat the actual Minotaur?

## Concept

You manage to pass the Sphinx's trial and as promised, it leads you to the real Minotaur. You managed to fend off its illusion before. Do you have what it takes to defeat the actual Minotaur?

## Objective

Reproduce the documented solution for 26. Return of Icarus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python, pwntools, gdb, checksec, file

## Phases

### exploitation: Solve

To start solving this challenge, we'll first look at the checksec output. (checksec provides all the compiler protections a binary has). Then the NX bit was enabled. The NX bit makes the stack unexecutable, this prevents any jump to shellcode attempts on the stack. The binary wasn't stripped, so all the debug symbols are there. There was Partial RELRO, which meant the GOT entries could overwritten. Also there is no canary, so exploiting the stack is made much more easier. To benefit from the sta

```bash
pwndbg> checksec
File:     /home/thecosmic/icarus
Arch:     amd64
RELRO:      Partial RELRO
Stack:      No canary found
NX:         NX enabled
PIE:        No PIE (0x400000)
Stripped:   No
```

**Expected:** pop_rdi_ret gadget + index[i] + address of readBox()

### exploitation: Solve (command 2)

To start solving this challenge, we'll first look at the checksec output. (checksec provides all the compiler protections a binary has). Then the NX bit was enabled. The NX bit makes the stack unexecutable, this prevents any jump to shellcode attempts on the stack. The binary wasn't stripped, so all the debug symbols are there. There was Partial RELRO, which meant the GOT entries could overwritten. Also there is no canary, so exploiting the stack is made much more easier. To benefit from the sta

Documented artifact:
0x00000000004012e8  leaknumbers
0x000000000040142b  readBox
0x0000000000401477  defeatMinotaur
0x00000000004014ab  enterLabyrinth
0x0000000000401503  generateFlag
0x000000000040161c  flyHigh
0x0000000000401631  main

**Expected:** pop_rdi_ret gadget + index[i] + address of readBox()

### exploitation: Solve (command 3)

To start solving this challenge, we'll first look at the checksec output. (checksec provides all the compiler protections a binary has). Then the NX bit was enabled. The NX bit makes the stack unexecutable, this prevents any jump to shellcode attempts on the stack. The binary wasn't stripped, so all the debug symbols are there. There was Partial RELRO, which meant the GOT entries could overwritten. Also there is no canary, so exploiting the stack is made much more easier. To benefit from the sta

```c
getRandom(a1: v2);
for ( i = 0; i <= 30; ++i )
	indices[i] = v2[i];
memset(s: flagbits, c: 98, n: v3 - 1);
for ( j = 0; j <= 30; ++j )
	flagbits[indices[j]] = s[j];
fseek(stream, off: 0, whence: 0);
fwrite(ptr: "Icarus flew too high! The wings were burnt and so was the secret\n", size: 1u, n: 0x41u, s: stream);
```

**Expected:** pop_rdi_ret gadget + index[i] + address of readBox()

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `26_Return_of_Icarus/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/26_Return_of_Icarus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
