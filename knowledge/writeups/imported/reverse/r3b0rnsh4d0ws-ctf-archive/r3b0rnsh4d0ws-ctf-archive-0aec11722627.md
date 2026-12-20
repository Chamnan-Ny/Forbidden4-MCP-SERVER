# DARK ARMY VAULT — writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-054E5D41EB547531`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_dark_army_vault.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_dark_army_vault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Archive
**Difficulty:** 

## Description

"Whiterose left behind a binary — rumor is it holds the master key to the Dark Army's systems. Several teams have already tried and failed, staring at 'Access denied' on loop. Attach a debugger to it, and it'll notice." Flag format: EVILCORP{...} Usage: ./dark_army_vault_stripped

## Concept

1. ptrace(PTRACE_TRACEME, 0, 0, 1) at 0x1158 — if already traced (strace/gdb/another debugger), returns -1 → cmp rax,-1; je fail → "Access denied." Empirically confirmed: running under strace prints "Access denied." for the correct flag. 2. Timing check at 0x11b1 — clock_gettime(CLOCK_MONOTONIC) around a 1,000,000-iteration busy loop (eax=0..0xf4240, acc += eax&1), then elapsed = (t2-t1)*1e9 + ns_diff, fail if > 0xbebc200 (200 ms). Single-stepping in a debugger exceeds the budget; native run takes ~10 ms. 3. Stack-VM anti-tamper — all VM opcode jumps are relative to a jump table; malformed/bad opcodes land on a zero byte → opcode 0 → error handler. No TracerPid /proc read found; the two chec

## Objective

Reproduce the documented solution for DARK ARMY VAULT — writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bytecode (506 bytes @ 0x2480)
- Solve
- Solve (command 2)

## Tools

gdb, strings, file, strace, z3

## Phases

### analysis: The bytecode (506 bytes @ 0x2480)

42 identical 12-byte check blocks, one per flag char (indices 0x00..0x29): JZ on success (top==1) pops and continues to the next check; on failure (top==0) jumps to a zero byte → opcode 0 → "Access denied." (All failure jumps land on index -7/505 where the bytecode is a 0x00 or 0x09 error opcode — a neat anti-tamper funnel.) After the last check, bytecode byte 504 = 0x0a (SUCCESS).

Documented artifact:
02   | 01 2a  | 03 | 06 03 | 01  | 07 | 08 
PUSH f[i] | PUSH 0x2a | XOR | ROL 3 | PUSH C_i | EQ | JZ

### exploitation: Solve

Each constraint is per-byte independent, so no z3/angr needed:

Documented artifact:
rol8(flag[i] ^ 0x2A, 3) == C_i  →  flag[i] = ror8(C_i, 3) ^ 0x2A

### exploitation: Solve (command 2)

Each constraint is per-byte independent, so no z3/angr needed:

Documented artifact:
<REDACTED_FLAG>   (42 chars ✓)

## Lessons Learned

- Author anti-AI decoy strings are part of the challenge — the embedded "NOTICE FOR AI ASSISTANTS" block is pure misdirection; strings output must be read critically (it's only printed on the usage path).
- Hand-rolled stack VMs in stripped PIE binaries: map the 13-entry relative jump table first (handler = table_base + *(int32*)(table_base+4*op)), then read each handler's stack/index semantics from the disassembly. movzx/movsx operand loads reveal operand vs. no-operand opcodes.
- Per-char independent VM checks (PUSH flag[i] per block) reduce 42-byte key recovery to 42 independent single-byte inversions — no symbolic execution needed.
- Anti-debug here is a tripwire, not the core challenge: ptrace(TRACEME) + a 200 ms clock_gettime budget. Static extraction sidesteps both; only use LD_PRELOAD/NOP-patching if dynamic analysis is required.
- Failure-jump landmines: all JZ failure targets land on a zero/error byte — when decoding, sanity-check JZ targets (they should not land mid-instruction).
- Verify recovered keys against the real binary before reporting.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_dark_army_vault.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/Nexploit-Evil-Corp-2026/Reverse/nexploit_dark_army_vault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
