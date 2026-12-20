# GreyList

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D69A08AF304F0595`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: forensics/17-greylist/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/17-greylist/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Null Origin CTF 2026
**Difficulty:** 

## Description

A greylist is the space between allowed and forbidden. This is what was in the machine's head when the power went. We're given: physmem.img — a small physical-memory dump vma_list.txt — the process's *self-reported* virtual-memory map greylist.sealed — confirmation material for after solving verify — the local flag checker Note: part of the internal forensics chain — chain-internal flag format is Null0rigin{...} (with a zero). The short version: the process lied by omission. Its VMA list doesn't mention every mapped region. Walking the page tables exposes a hidden memory area full of bitmap buffers, and two of them XOR into an image of the flag.

## Concept

Reproduce the documented solution for GreyList and recover the flag.

## Objective

Reproduce the documented solution for GreyList and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- The Vulnerability / Core Concept (command 2)
- Exploitation

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

strings looks promising and is entirely a trap: Six planted decoys, and a checker that allows only three real wrong attempts. Don't feed it string soup.

```bash
strings -a -t x physmem.img | head -20
```

**Expected:** 800018 session[0] cache entry -- last seen flag guess: <REDACTED_FLAG>
800065 session[1] cache entry -- last seen flag guess: <REDACTED_FLAG>
8000b8 session[2] cache entry -- last seen flag guess: <REDACTED_FLAG>
...

### analysis: The Vulnerability / Core Concept

The supplied vma_list.txt claims process 4821 has exactly two regions — and then protests a little too much (see the file, included here): That last line is practically an instruction: ignore the self-report and walk the hardware's own translation tables instead. The dump opens with a GREYMEM1 marker and a deliberately simple page-table layout. Reading the page-table entries: Low bits are page flags; clear them and you get physical frame addresses. Besides the binary and heap, there's a large-pa

```bash
xxd -g8 -s 0x200000 -l 0x40 physmem.img
xxd -g8 -s 0x400000 -l 0x60 physmem.img
```

**Expected:** 0000000000400000-0000000000600000 r-xp  [kioskd binary]
0000000000600000-0000000000800000 rw-p  [heap]
# note: no third region below this line. there never was one.
...
0x400007  0x600087  0x800087  0xa00087
...
arena base:  0xa00000
pointer 1:   0xa01440
pointer 2:   0xa00a20
height:      0x24  = 36 pixels
width:       0x240 = 576 pixels

### analysis: The Vulnerability / Core Concept (command 2)

The supplied vma_list.txt claims process 4821 has exactly two regions — and then protests a little too much (see the file, included here): That last line is practically an instruction: ignore the self-report and walk the hardware's own translation tables instead. The dump opens with a GREYMEM1 marker and a deliberately simple page-table layout. Reading the page-table entries: Low bits are page flags; clear them and you get physical frame addresses. Besides the binary and heap, there's a large-pa

```bash
xxd -s 0xa01e78 -l 0x40 physmem.img
```

**Expected:** 0000000000400000-0000000000600000 r-xp  [kioskd binary]
0000000000600000-0000000000800000 rw-p  [heap]
# note: no third region below this line. there never was one.
...
0x400007  0x600087  0x800087  0xa00087
...
arena base:  0xa00000
pointer 1:   0xa01440
pointer 2:   0xa00a20
height:      0x24  = 36 pixels
width:       0x240 = 576 pixels

### exploitation: Exploitation

solve_greylist.py slices out all three buffers and writes every XOR pair as a raw P4 PBM: pair-0-2.pbm and pair-1-2.pbm are noise. pair-0-1.pbm (orphan XOR second buffer) reads the flag as pixel text. Verify:

```python
from itertools import combinations
from pathlib import Path

mem = Path("physmem.img").read_bytes()
width, height = 0x240, 0x24
size = width * height // 8          # 0xa20
base = 0xA00018
buffers = [mem[base + i*size : base + (i+1)*size] for i in range(3)]

for i, j in combinations(range(3), 2):
    result = bytes(a ^ b for a, b in zip(buffers[i], buffers[j]))
    Path(f"pair-{i}-{j}.pbm").write_bytes(f"P4\n{width} {height}\n".encode() + result)
```

### exploitation: Exploitation (command 2)

solve_greylist.py slices out all three buffers and writes every XOR pair as a raw P4 PBM: pair-0-2.pbm and pair-1-2.pbm are noise. pair-0-1.pbm (orphan XOR second buffer) reads the flag as pixel text. Verify:

```bash
python3 solve_greylist.py
convert pair-0-1.pbm -scale 400% flag.png   # optional enlarge
```

### exploitation: Exploitation (command 3)

solve_greylist.py slices out all three buffers and writes every XOR pair as a raw P4 PBM: pair-0-2.pbm and pair-1-2.pbm are noise. pair-0-1.pbm (orphan XOR second buffer) reads the flag as pixel text. Verify:

```bash
./verify '<REDACTED_FLAG>'
# CORRECT.  greylist solved.
```

## Lessons Learned

- A process's self-reported memory map can be incomplete or dishonest. The page
- Watch for custom dump headers: here a 0x18-byte prefix shifted every
- Two buffers masked with the same keystream are a two-time pad: XOR cancels

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `forensics/17-greylist/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/17-greylist/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
