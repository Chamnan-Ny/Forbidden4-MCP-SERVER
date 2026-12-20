# PWN#002 — Deep Vault Terminal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6670063FA0D37E02`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/pwn/pwn002-notes.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn002-notes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** Unknown
**Difficulty:** 

## Description

Same "Vault" family as PWN#001 but PIE + stripped, seccomp implemented as a raw BPF filter that blocks only execve (59) and openat (257) — open (2) is allowed, plus read/write. The win: 1. Leak PIE base from the built-in banner Vault seal: %016lx (prints base+0x13a6). 2. Leak the canary (73-byte "name" read overwrites canary[0], puts("Hello, ")+puts(buf) echoes it). 3. Stage 1 ROP: puts(puts@GOT) to leak libc — rdi is built with the binary's *injected* pop rax; ret + pop rcx; ret + pext rdi, rax, rcx; ret trio — then jump back to the state-machine entry 0x1676 to restart cleanly. 4. Stage 2 ROP: open(base+0x4070 /* "/flag/flag.txt" pre-decoded in .bss */, 0) → xchg eax, edi (fd → rdi) → read

## Concept

Function 0x1676 is a state machine ([rbp-0x58] = state, [rbp-0x5c] = sub-index, two jump tables at 0x20a0 / 0x20e0) driving the prompt loop. Decoded jump tables: Buffer rbp-0x50, canary rbp-0x8 → distance 0x48 = 72 bytes. Name read = 0x49 = 73 bytes ⇒ byte 73 lands on canary[0]. puts(buf) (state 7) then echoes 72 name bytes + canary bytes until a NUL → canary leak (reconstruct b"\x00" + leaked[:7]). Message read = 0x100 = 256 bytes ⇒ classic stack BOF: overwrite saved rbp and the return address. The function's ret is our ROP entry point. The state machine runs once per call 0x1676; main re-calls it in a loop, so returning to 0x1676 restarts the whole name→message flow (fresh frame, fresh rea

## Objective

Reproduce the documented solution for PWN#002 — Deep Vault Terminal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. seccomp — raw BPF, not libseccomp

## Tools

strings, file

## Phases

### analysis: 3. seccomp — raw BPF, not libseccomp

0x12b1 builds a sock_filter[] on the stack and calls prctl(PR_SET_NO_NEW_PRIVS,1,0,0,0) then prctl(PR_SET_SECCOMP, 2, &filter). Filter instructions (5×8 bytes): ⇒ only execve (59) and openat (257) are blocked. Everything else — including open (2) — is allowed. So the intended win is open("/flag/flag.txt") + read + write, not execve.

Documented artifact:
LD  [0]            ; load seccomp_data.nr
JEQ 59   jt=2 jf=0 ; if nr == execve   -> KILL
JEQ 257  jt=1 jf=0 ; if nr == openat   -> KILL
RET  ALLOW (0x7fff0000)
RET  KILL  (0)

## Lessons Learned

- PIE leak from a printf("%016lx", base+const) banner → base = leak - const.
- Pre-decoded secret strings in .bss are a gift: reference them by PIE-relative address.
- pext rdi, rax, rcx ; ret with rcx = -1 = a pop rdi when the binary has none.
- seccomp can be raw BPF; decode sock_filter[] from the disassembly (JEQ nr jt jf k).
- Two-stage ret2libc via re-entering the entry function (call 0x1676 in a main loop).
- xchg eax, edi ; ret to move a syscall return value (a fd) into rdi for the next call.

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/pwn/pwn002-notes.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn002-notes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
