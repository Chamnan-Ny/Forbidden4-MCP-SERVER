# Reversing-II 100 (NES reverse engineering)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-251E1EA65CF7ADA3`
> Repository: p4-team/ctf
> Original path: 2020-10-04-trendmicro/re-2-100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-10-04-trendmicro/re-2-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2020 10 04 Trendmicro
**Difficulty:** 

## Description

Public 2020 10 04 trendmicro write-up for Reversing-II 100 (NES reverse engineering).

## Concept

Public 2020 10 04 trendmicro write-up for Reversing-II 100 (NES reverse engineering).

## Objective

Reproduce the documented solution for Reversing-II 100 (NES reverse engineering) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [~/ctf/2020/trendmicro/nes-re/fceux]$ nix-shell '' -A fceux
[nix-shell:~/ctf/2020/trendmicro/nes-re/fceux]$ $buildPhase

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```cpp
// x6502.cpp, in X6502_Run, around line 490
   IncrementInstructionsCounters();

   _PI=_P;
   b1=RdMem(_PC);

   ADDCYC(CycTable[b1]);
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
// x6502.cpp, in X6502_Run, around line 490
   IncrementInstructionsCounters();

   _PI=_P;

+  static bool seenPC[0x10000] = {0};
+  if (!seenPC[_PC]) {
+      printf("New PC: 0x%04x\n", _PC);
+      seenPC[_PC]=1;
+  }

   b1=RdMem(_PC);

   ADDCYC(CycTable[b1]);

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
New PC: 0x94af
New PC: 0x94b1
New PC: 0x92d7
New PC: 0x92d9
New PC: 0x9309
New PC: 0x930b
New PC: 0x930e
New PC: 0x9311
New PC: 0x9314
New PC: 0x9315
New PC: 0x9317

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
00:94A9:A5 31     LDA $0031 = #$C0
 00:94AB:29 40     AND #$40
 00:94AD:F0 04     BEQ $94B3 ------- jumps-.
 00:94AF:E6 33     INC $0033 = #$00         \    <- only runs on collision
 00:94B1:E6 34     INC $0034 = #$00         |    <-
 00:94B3:AD E9 04  LDA $04E9 = #$C4 <- here '

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
00:9739:A4 36     LDY $0036 = #$C4
 00:973B:B9 F8 03  LDA $03F8,Y @ $04BC = #$00
 00:973E:85 31     STA $0031 = #$C0            <-- useless write
 00:9740:A4 31     LDY $0031 = #$C0                read it again immediately (ever heard about TAY?)
 00:9742:B9 14 99  LDA $9914,Y @ $99D8 = #$00      index into a table
 00:9745:85 31     STA $0031 = #$C0            <-- remember the flags

## Source

- Repository: `p4-team/ctf`
- Path: `2020-10-04-trendmicro/re-2-100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-10-04-trendmicro/re-2-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
