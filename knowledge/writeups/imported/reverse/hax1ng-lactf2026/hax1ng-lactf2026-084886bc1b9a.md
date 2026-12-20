# Starless-C Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FBE05C0D17E0C81`
> Repository: hax1ng/LACTF2026
> Original path: rev/starless_c/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/starless_c/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a binary called starless_c and a hint referencing "The Starless Sea" by Erin Morgenstern: "The son of the fortune-teller stands before three doors. A bee. A key. A flag."* Running the binary gives us this cryptic message: Then it waits for input. Typing WASD moves us around, and 'f' presumably tries to get the flag. But pressing 'f' immediately just crashes. There must be something we need to do first.

## Concept

We're given a binary called starless_c and a hint referencing "The Starless Sea" by Erin Morgenstern: "The son of the fortune-teller stands before three doors. A bee. A key. A flag."* Running the binary gives us this cryptic message: Then it waits for input. Typing WASD moves us around, and 'f' presumably tries to get the flag. But pressing 'f' immediately just crashes. There must be something we need to do first.

## Objective

Reproduce the documented solution for Starless-C Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Challenge
- Initial Recon
- The Flag Chain
- The Critical Discovery

## Tools

netcat, python, gdb, file

## Phases

### analysis: The Challenge

We're given a binary called starless_c and a hint referencing "The Starless Sea" by Erin Morgenstern: "The son of the fortune-teller stands before three doors. A bee. A key. A flag."* Running the binary gives us this cryptic message: Then it waits for input. Typing WASD moves us around, and 'f' presumably tries to get the flag. But pressing 'f' immediately just crashes. There must be something we need to do first.

Documented artifact:
There is a flag in the binary.
  (The flag is a metaphor but also still a flag.)
  (The binary could rightly be considered a gimmick.)
A person this far into a challenge has their path to follow...

**Expected:** gives us this cryptic message: Then it waits for input.

### recon: Initial Recon

First things first - what are we dealing with? Interesting - no section headers. Opening it in Binary Ninja reveals something wild: the binary has 23 separate memory-mapped regions, each at addresses like 0x67679000, 0x6767a000, etc. Each region is basically a self-contained "cell" with its own code.

```bash
file starless_c
starless_c: ELF 64-bit LSB executable, x86-64, statically linked, no section header
```

**Expected:** reveals something wild: the binary has 23 separate memory-mapped regions, each at addresses like 0x67679000, 0x6767a000, etc.

### flag_recovery: The Flag Chain

Pressing 'f' jumps to cell 0x6767a000 at offset 0. If that cell is active (NOPs), it falls through to a jump instruction that goes to the next cell. This creates a chain: All 5 cells must be active for the chain to complete without crashing.

**Expected:** 6767a → 67682 → 6768a → 67691 → 67692 → 0x42069000 (FLAG!)

### recon: The Critical Discovery

I wrote a BFS solver to find the path, but it kept finding nothing. After millions of states searched - nothing. Something was wrong. Time for GDB. I ran info proc mappings to see what's actually loaded in memory: Cell 67693 doesn't exist! This is huge. Several moves have 67693 as their save target: 67695 'a': dest=67694, save=67693 67691 'd': dest=67692, save=67693 67683 's': dest=6768b, save=67693 If you try to activate cell 67693, the binary writes to unmapped memory → SEGFAULT. This means: 1

Documented artifact:
0x67679000 - mapped
0x6767a000 - mapped
...
0x67692000 - mapped
0x67693000 - NOT MAPPED!!!
0x67694000 - mapped
...

### exploitation: The Corrected Solver

Armed with this knowledge, I rewrote the solver to account for unmapped save targets: Running the corrected solver finally found a solution: 145 moves! That's a long path, but it works.

```python
# If destination is active and save_target is unmapped, move is INVALID
if dest in active and save not in MAPPED:
    return None  # This would crash!
```

### exploitation: The Corrected Solver (command 2)

Armed with this knowledge, I rewrote the solver to account for unmapped save targets: Running the corrected solver finally found a solution: 145 moves! That's a long path, but it works.

Documented artifact:
Iter 538501: h=0, path len=145
*** SOLUTION FOUND ***

### exploitation: The Solution

Testing locally with a dummy flag.txt: It works! The flag function at 0x42069000 opens and prints flag.txt.

```bash
echo "test_flag" > flag.txt
printf "sdddd...waaf" | ./starless_c
...
test_flag
```

**Expected:** sddddswaasdwaaasdssawwdwddsawasassdddwsddwasaaaawwdwdddsawaasassdddwwdwasssaaawwdwwassdddssddwasaaawwddwdsaaawdasssddwsddwawaawasdddssawdwaaddwaaf

### flag_recovery: Getting the Real Flag

The flag references 0xCC which is the int3 (breakpoint) instruction - fitting since the binary is full of them as padding!

```bash
printf "sddddswaasdwaaasdssawwdwddsawasassdddwsddwasaaaawwdwdddsawaasassdddwwdwasssaaawwdwwassdddssddwasaaawwddwdsaaawdasssddwsddwawaawasdddssawdwaaddwaaf" | nc chall.lac.tf 32223
```

### flag_recovery: Getting the Real Flag (command 2)

The flag references 0xCC which is the int3 (breakpoint) instruction - fitting since the binary is full of them as padding!

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Trust but verify: Just because a cell address appears in the code doesn't mean it's mapped 2.
- Dynamic analysis is your friend: GDB's info proc mappings revealed what static analysis couldn't 3.
- Token routing puzzles: When tokens can only transform (never duplicate), the path constraints become very tight 4.
- Self-modifying code: Cells writing NOPs or crash code to each other is a clever mechanic

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `rev/starless_c/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/starless_c/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
