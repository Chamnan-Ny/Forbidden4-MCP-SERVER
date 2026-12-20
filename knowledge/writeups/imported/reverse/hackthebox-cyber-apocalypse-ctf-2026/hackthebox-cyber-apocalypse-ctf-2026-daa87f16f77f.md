# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9ED325BEF8F8A144`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/Secondhand/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Secondhand/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Secondhand 13th June 2026 Prepared By: Kailash S Challenge Author(s): Kailash S Difficulty: Insane

## Concept

Secondhand 13th June 2026 Prepared By: Kailash S Challenge Author(s): Kailash S Difficulty: Insane

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Comfortable loading a stripped ELF into a decompiler (Ghidra, IDA, Binary Ninja, radare2, whatever you like) and reading x86-64
- Knowing how to drive a debugger: set a breakpoint, single step, read a register
- Enough Python to glue a disassembly library (like Capstone) around a byte buffer
- A stubborn streak, because this challenge wants you to doubt your tools

## Tools

python, file, ghidra, radare2

## Phases

### analysis: Analysing the Given Files

The release zip contains exactly one thing: No source, no README, no helpful hints. Just a binary. Let us see what it is: It is a 64-bit Linux executable. It says "not stripped", but do not get excited, because almost everything has been stripped anyway. Look at the symbol table: Two function names survive, and that is it. b_roll and threat_level_midnight. When a binary goes to the trouble of stripping itself down to two named functions, those two names are not a gift. They are bait. Hold that t

```bash
file secondhand
secondhand: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked,
interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, not stripped
```

**Expected:** re_secondhand/
└── secondhand
...
$ nm secondhand
0000000000401370 T b_roll
00000000004014f0 T threat_level_midnight

### analysis: Just running it

Before reversing anything, throw some input at it and watch what happens. The program reads one line from stdin. So it prints flavor text and exits. Read that second paragraph again, because the challenge is being unusually honest with you. "It only feeds clean if you start the page from the inner crease, not from the top." That is the entire mechanic of the challenge described as office furniture. You are going to start reading from the wrong place, and that is why it keeps jamming. Keep that l

```text
$ printf 'AAAAAAAA' | ./secondhand
This is a rough cut. What is playing is the version we agreed to air, not the version
that happened. The honest take got cut. It is still in here, it is just not the one running.
Facilities, second floor printer. It jams on one page every run, the page in the middle
that everyone flips straight past. The part everyone ignores. Whoever last cleared it left
a note on the tray: it only feeds clean if you start the page from the inner crease, not
from the top. Feeding it from the top is why it keeps jamming. Marked low priority.
```

### flag_recovery: The first thing that looks like a flag check: `b_roll`

Open the binary in your decompiler and go straight to b_roll, because it is named and it is right there. What you find looks fantastic. It reads a fixed-length string (28 bytes), runs each byte through a small reversible chain (an additive skew based on position, a byte rotation, and a one-byte feedback value that mixes each character forward into the next comparison), and checks the result against a fixed table. Cleaned up, the check is essentially this: Every operation here is invertible, and

```c
t[i]   = rotl8( (in[i] + i*0x1F) & 0xFF, 3 ) ^ chain;
chain  = (chain + in[i]) & 0xFF;       // chain starts at 0x5A
// accept iff t[i] == b_roll_target[i] for all i
```

### flag_recovery: The first thing that looks like a flag check: `b_roll` (command 2)

Open the binary in your decompiler and go straight to b_roll, because it is named and it is right there. What you find looks fantastic. It reads a fixed-length string (28 bytes), runs each byte through a small reversible chain (an additive skew based on position, a byte rotation, and a one-byte feedback value that mixes each character forward into the next comparison), and checks the result against a fixed table. Cleaned up, the check is essentially this: Every operation here is invertible, and

```c
in[i] = ( rotr8(target[i] ^ chain, 3) - i*0x1F ) & 0xFF;
```

### analysis: Why your disassembler cannot show you this

Here is where you end up writing your own tool, and not because you are showing off. Every disassembler you own commits to one alignment and renders the region once. You can nudge them, but you cannot get a clean side-by-side of "the stream from N" and "the stream from N+k" out of the same bytes on demand. Worse, since the symbol table only has b_roll and threat_level_midnight, the hot region is not even labelled. Look at how the static disassembly presents it, buried inside the address space of

Documented artifact:
0000000000401dd0 :
  401dd0:  55                 push   %rbp
  401dd1:  48 89 e5           mov    %rsp,%rbp
  401dd4:  48 b8 49 ba be ba de c0 37 13   movabs $0x1337c0debabeba49,%rax
  401dde:  49 b8 4c 39 d0 75 01 c3 31 c0   movabs $0xc031c30175d0394c,%r8
  401de8:  31 c9              xor    %ecx,%ecx
  401dea:  0f b6 14 0f        movzbl (%rdi,%rcx,1),%edx
  401dee:  48 31 d0           xor    %rdx,%rax
  401df1:  48 c1 c0 0b        rol    $0xb,%rax
  401df5:  49 0f af c0        imul   %r8,%rax
  401df9:  ff c1              inc    %ecx
  401dfb:  39 f1              cmp    %esi,%ecx
  401dfd:  75 eb              jne    401dea
  401dff:  5d                 pop    %rbp
  401e00:  c3                 ret

**Expected:** showing off.

### analysis: Why your disassembler cannot show you this (command 2)

Here is where you end up writing your own tool, and not because you are showing off. Every disassembler you own commits to one alignment and renders the region once. You can nudge them, but you cannot get a clean side-by-side of "the stream from N" and "the stream from N+k" out of the same bytes on demand. Worse, since the symbol table only has b_roll and threat_level_midnight, the hot region is not even labelled. Look at how the static disassembly presents it, buried inside the address space of

```bash
python3 sweep.py
[*] hot region   : file offset 0x1dd0, 49 bytes
[*] region bytes : 554889e548b849babebadec0371349b84c39d07501c331c031c90fb6140f4831d048c1c00b490fafc0ffc139f175eb5dc3
[*] sweeping linear disassembly from offsets 0..16
```

**Expected:** showing off.

### analysis: Why your disassembler cannot show you this (command 3)

Here is where you end up writing your own tool, and not because you are showing off. Every disassembler you own commits to one alignment and renders the region once. You can nudge them, but you cannot get a clean side-by-side of "the stream from N" and "the stream from N+k" out of the same bytes on demand. Worse, since the symbol table only has b_roll and threat_level_midnight, the hot region is not even labelled. Look at how the static disassembly presents it, buried inside the address space of

Documented artifact:
=== offset N+6 (start 0x06) ===   <==== REAL CHECK (N+k, k=6)
  0x06: 49babebadec0371349b8   movabs r10, 0xb8491337c0debabe   <-- check chain begins
  0x10: 4c39d0                 cmp rax, r10
  0x13: 7501                   jne 0x16
  0x15: c3                     ret
  0x16: 31c0                   xor eax, eax
  ...

**Expected:** showing off.

### analysis: Finding `k`: the offset nobody wrote down

The offset N+6 is never written as a constant anywhere. There is no jmp N+6, no lea pointing at it, no relocation. If you grep for the landing address you find nothing, which is intentional. So how does the CPU get there? Look just above the hot region, at the dispatcher: This is the guardrail. k is computed at runtime from the input length: The only address the binary names is N (0x401dd0). The +k part only ever exists inside a register, and the jump is indirect (jmp *%rdx), so static analysis

Documented artifact:
401d90:  48 89 d0           mov    %rdx,%rax           ; rax = computed value
401d93:  55                 push   %rbp
401d94:  41 89 f3           mov    %esi,%r11d          ; r11 = input length (runtime)
401d97:  41 83 e3 1f        and    $0x1f,%r11d         ; r11 &= 0x1f
401d9b:  41 83 f3 0e        xor    $0xe,%r11d          ; r11 ^= 0xE   -> this is k
401d9f:  48 8d 15 2a 00 00 00 lea  0x2a(%rip),%rdx     # 401dd0    <- only ref is to N
401da6:  4c 01 da           add    %r11,%rdx           ; rdx = N + k
401da9:  4c 8d 1d 13 00 00 00 lea  0x13(%rip),%r11     # landing pad (return path)
401db0:  41 53              push   %r11
401db2:  4c 8d 1d 04 00 00 00 lea  0x4(%rip),%r11      # second landing pad
401db9:  41 53              push   %r11
401dbb:  ff e2              jmp    *%rdx               ; <-- indirect jump into N + k

**Expected:** return path, those two push/lea pairs before the jump.

**Fallback:** If you grep for the landing address you find nothing, which is intentional.

### analysis: Finding `k`: the offset nobody wrote down (command 2)

The offset N+6 is never written as a constant anywhere. There is no jmp N+6, no lea pointing at it, no relocation. If you grep for the landing address you find nothing, which is intentional. So how does the CPU get there? Look just above the hot region, at the dispatcher: This is the guardrail. k is computed at runtime from the input length: The only address the binary names is N (0x401dd0). The +k part only ever exists inside a register, and the jump is indirect (jmp *%rdx), so static analysis

Documented artifact:
k = (len & 0x1f) ^ 0xE

**Expected:** return path, those two push/lea pairs before the jump.

**Fallback:** If you grep for the landing address you find nothing, which is intentional.

### analysis: Finding `k`: the offset nobody wrote down (command 3)

The offset N+6 is never written as a constant anywhere. There is no jmp N+6, no lea pointing at it, no relocation. If you grep for the landing address you find nothing, which is intentional. So how does the CPU get there? Look just above the hot region, at the dispatcher: This is the guardrail. k is computed at runtime from the input length: The only address the binary names is N (0x401dd0). The +k part only ever exists inside a register, and the jump is indirect (jmp *%rdx), so static analysis

Documented artifact:
k = (8 & 0x1f) ^ 0xE = 8 ^ 0xE = 6

**Expected:** return path, those two push/lea pairs before the jump.

**Fallback:** If you grep for the landing address you find nothing, which is intentional.

### analysis: The data-as-code table: rebuilding `computed`

We know success means computed == 0xb8491337c0debabe. Now we need to know how computed is built from our eight input bytes. The function that builds it does not keep its logic in plain instructions. Instead there is an inert blob sitting in .rodata, and a routine that unscrambles that blob into real x86-64 machine code, copies it into a fresh memory page, flips that page to executable, and calls it. The bytes that actually run live in memory the program wrote at runtime, so the static .text neve

```bash
python3 emulate_table.py
[+] scan converged: exactly one window rebuilds to a clean stub.
[*] table   : 38 bytes @ file offset 9600 (0x2580)  vaddr 0x402580
[*] rebuilt : 4889f849bbefbeaddea5a5a5a54c31d848c1c01149bbb301000000010000490fafc348f7d0c3

[*] disassembly of the rebuilt (assembled) bytes:
    0x00: mov rax, rdi
    0x03: movabs r11, 0xa5a5a5a5deadbeef
    0x0d: xor rax, r11
    0x10: rol rax, 0x11
    0x14: movabs r11, 0x100000001b3
    0x1e: imul rax, r11
    0x22: not rax
    0x25: ret
```

**Expected:** shows them and is never modified.

### analysis: The data-as-code table: rebuilding `computed` (command 2)

We know success means computed == 0xb8491337c0debabe. Now we need to know how computed is built from our eight input bytes. The function that builds it does not keep its logic in plain instructions. Instead there is an inert blob sitting in .rodata, and a routine that unscrambles that blob into real x86-64 machine code, copies it into a fresh memory page, flips that page to executable, and calls it. The bytes that actually run live in memory the program wrote at runtime, so the static .text neve

Documented artifact:
computed = ~( rol64( (x ^ K1), 17 ) * MUL )

    K1  = 0xA5A5A5A5DEADBEEF      (xor mask)
    ROT = 17                       (rotate-left amount)
    MUL = 0x00000100000001B3       (odd, so invertible mod 2^64)

**Expected:** shows them and is never modified.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/Secondhand/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Secondhand/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
