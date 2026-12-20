# PWN#Epsilon — RISC-V Stack Canary Leak + ROP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E11D4B0931FFEB8C`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/pwn/pwn-epsilon.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn-epsilon.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

The binary is statically linked and stripped — good news (every libc gadget we need is in the binary itself, no PIE/ASLR to worry about) and bad news (no symbols, so gadgets must be located by disassembling raw bytes). Remote service is exposed through socat: So each TCP connection forks a fresh qemu-riscv64-static running /challenge/vault, dropping privileges to nobody. The CTF infra forwards external port 5003 → container port 5000. The interaction is a classic two-stage "name + message" prompt:

## Concept

The binary is statically linked and stripped — good news (every libc gadget we need is in the binary itself, no PIE/ASLR to worry about) and bad news (no symbols, so gadgets must be located by disassembling raw bytes). Remote service is exposed through socat: So each TCP connection forks a fresh qemu-riscv64-static running /challenge/vault, dropping privileges to nobody. The CTF infra forwards external port 5003 → container port 5000. The interaction is a classic two-stage "name + message" prompt:

## Objective

Reproduce the documented solution for PWN#Epsilon — RISC-V Stack Canary Leak + ROP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Reconnaissance
- 1. Reconnaissance (command 2)
- 1. Reconnaissance (command 3)
- Stage 1 — Canary leak via `%s

## Tools

socat, python, pwntools, file

## Phases

### recon: 1. Reconnaissance

The binary is statically linked and stripped — good news (every libc gadget we need is in the binary itself, no PIE/ASLR to worry about) and bad news (no symbols, so gadgets must be located by disassembling raw bytes). Remote service is exposed through socat: So each TCP connection forks a fresh qemu-riscv64-static running /challenge/vault, dropping privileges to nobody. The CTF infra forwards external port 5003 → container port 5000. The interaction is a classic two-stage "name + message" promp

```bash
file vault
vault: ELF 64-bit LSB executable, UCB RISC-V, RVC, double-float ABI,
       version 1 (GNU/Linux), statically linked,
       BuildID[sha1]=8853ac948f2a7eaee1cb7640e5a3b247c1141a26,
       for GNU/Linux 4.15.0, stripped
```

### recon: 1. Reconnaissance (command 2)

The binary is statically linked and stripped — good news (every libc gadget we need is in the binary itself, no PIE/ASLR to worry about) and bad news (no symbols, so gadgets must be located by disassembling raw bytes). Remote service is exposed through socat: So each TCP connection forks a fresh qemu-riscv64-static running /challenge/vault, dropping privileges to nobody. The CTF infra forwards external port 5003 → container port 5000. The interaction is a classic two-stage "name + message" promp

```bash
# /entrypoint.sh (read post-shell)
exec socat -d -d TCP-LISTEN:5000,reuseaddr,fork \
    EXEC:"qemu-riscv64-static /challenge/vault",su=nobody
```

### recon: 1. Reconnaissance (command 3)

The binary is statically linked and stripped — good news (every libc gadget we need is in the binary itself, no PIE/ASLR to worry about) and bad news (no symbols, so gadgets must be located by disassembling raw bytes). Remote service is exposed through socat: So each TCP connection forks a fresh qemu-riscv64-static running /challenge/vault, dropping privileges to nobody. The CTF infra forwards external port 5003 → container port 5000. The interaction is a classic two-stage "name + message" promp

Documented artifact:
Enter your name: 
Leave a message for the vault keeper: 
Message received.

### analysis: Stage 1 — Canary leak via `%s`

The name buffer is exactly 64 bytes, but read() accepts more and printf("%s", name) walks past the null terminator. RISC-V stack-canary layout (LSB first) places a mandatory 0x00 byte at the bottom of the canary, which printf would normally stop at. By writing 65 bytes (64 filler + one byte overwriting that null LSB), we turn the canary into a printable string and leak the upper 7 bytes: Caveat: if any of b1..b7 is itself 0x00, the leak is truncated early. Empirically ~30–60 % of attempts fail t

**Expected:** AAAA...AAAA B | 00 b1 b2 b3 b4 b5 b6 b7 | saved s0 | saved ra
              ^-- overwritten to 'B' (0x42), so printf walks through

## Lessons Learned

- Static + stripped ≠ hard. On RISC-V (and any static binary), the entire syscall surface is reachable from inside the binary; you don't need a libc leak. A single li a7, ; ecall stub plus a few stack-spilling gadgets is enough to call any syscall.
- RVC gadget hunting is forgiving. Compressed 16-bit instructions mean there are *lots* of half-aligned c.ldsp / jr ra sequences to choose from. The trick is finding ones whose addi16sp increment matches the slots you actually need to fill — picking three different gadgets with three different addi16s
- RISC-V canary LSB is your friend. Like x86-64, RISC-V stack cookies terminate with 0x00, which %s honors. One byte of overwrite turns the canary into a printable string and leaks the upper 7 bytes. The catch on this challenge: any of those 7 bytes may also be 0x00, so the leak is probabilistic — jus
- su=nobody ≠ dead end. socat drops to nobody (uid 65534), but /flag/flag.txt is mode 444 and world-readable, so once you have any shell the flag is one cat away.
- qemu-riscv64-static ≠ ASLR. The binary is mapped at a fixed address inside QEMU user-mode, so the file vaddr of "/bin/sh" and the gadgets is identical across every connection — no need to leak a base address.

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/pwn/pwn-epsilon.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn-epsilon.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
