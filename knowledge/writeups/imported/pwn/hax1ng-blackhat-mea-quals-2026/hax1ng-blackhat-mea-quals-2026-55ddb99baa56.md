# Teto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-692659044E315D3E`
> Repository: hax1ng/blackhat-mea-quals-2026
> Original path: pwn/teto/README.md
> Source: https://github.com/hax1ng/blackhat-mea-quals-2026/blob/1b4472013226659ef685fbadc3dcae05652aaf3c/pwn/teto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

teto is a terminal Tetris game with a tiny signed-coordinate mistake: set_cell accepts y == -1, so under the right conditions a pressure-kicked vertical I piece locks one cell *above* the board and ORs a bit into stack memory just before Game.stage. That's an OR-only one-bit write per suitable I piece. The game never seeds rand(), so the piece sequence is identical every run — meaning we can pre-compute deterministic Tetris plans that play thousands of pieces and reserve specific I pieces as writes. Those writes first widen Game.width (turning the renderer into a stack leak that defeats PIE/libc/stack ASLR), then edit saved RBP and the return address to re-enter main, and finally build an ex

## Concept

Reproduce the documented solution for Teto and recover the flag.

## Objective

Reproduce the documented solution for Teto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- What we're given
- Initial analysis
- The vulnerability / core idea
- The vulnerability / core idea (command 2)

## Tools

python, pwntools, docker

## Phases

### analysis: What we're given

A small live Tetris clone plus its source (challenge/teto.c), the challenge ELF (challenge/teto), a supplied loader + libc, and a Docker recipe (challenge/Dockerfile, challenge/compose.yml). The relevant structures:

```c
typedef struct {
    uint32_t score;
    uint16_t height;
    uint16_t width;      // immediately before stage[]
    uint8_t  stage[40];  // 10 cols * 20 rows, 2 bytes per row
} Game;
```

### analysis: Initial analysis

A cell is set like this: y == -1 indexes *before* stage[], i.e. into width and beyond onto the stack. Normally pieces above the board aren't locked — but the ceiling-pressure mechanic changes that.

```c
static void set_cell(Game *g, int x, int y) {
    if (x = g->width) return;
    if (y >= (int)g->height) return;
    int idx = y * (int)ROW_BYTES + (x >> 3);
    g->stage[idx] |= (uint8_t)(1u << (x & 7));   // OR-write, bit we choose
}
```

### analysis: The vulnerability / core idea

1. Getting a write out of bounds. Once the board has held ≥ 60 occupied cells, a permanent ceiling_pressure flag is latched. Rotating a tall piece as it enters the board triggers special upward kicks (tall_entry_kicks), moving a vertical I piece so three cells sit above the board and the bottom cell locks at y = -1. lock_piece() then calls set_cell() with the negative index. 2. It's OR-only. g->stage[idx] |= 1 << bit can only flip a 0 bit to 1. For a target qword at byte offset O from stage and

Documented artifact:
x = 8 * (O + floor(b/8) + 2) + (b mod 8)       // the +2 absorbs the 2-byte row stride

### analysis: The vulnerability / core idea (command 2)

1. Getting a write out of bounds. Once the board has held ≥ 60 occupied cells, a permanent ceiling_pressure flag is latched. Rotating a tall piece as it enters the board triggers special upward kicks (tall_entry_kicks), moving a vertical I piece so three cells sit above the board and the bottom cell locks at y = -1. lock_piece() then calls set_cell() with the negative index. 2. It's OR-only. g->stage[idx] |= 1  stack base:  S       = leaked_argv - 384
S+128  PIE main pointer          -> PIE base     = leaked_main - 0x2e44
S+256  libc startup (libc+0x2a28b) -> libc base   = leaked - 0x2a28b

### exploitation: Exploitation

Because the primitive is so weak (one chosen bit per I piece), the exploit reuses pointers already on the startup stack instead of writing full addresses: First game (18 writes after widening). Change saved RBP and the return address: main() checks its canary (ZF set → jne not taken), does its own leave loading our S+280 into RBP, then the gadget's leave; ret pops S+400 into RBP and returns into the existing main pointer at S+288 — re-entering main without writing a full PIE pointer. Six writes

**Expected:** [S+88] : S+248        -> S+280          (1 bit, favorable alignment)
[S+96] : libc+0x2a1ca -> libc+0x12a5fe  (5 bits)  ; gadget = `jne; leave; ret`
...
[S+296] = libc + 0xef52b

### analysis: A sneaky libc mismatch

The supplied challenge/libc.so.6 is *not* the libc used by the Docker image / remote service: Their startup leak offset happens to coincide (so the leak looks perfect) but the gadgets differ — later gadgets crashed until the real runtime libc was extracted from the pinned Ubuntu 24.04 image into runtime/. The exploit always uses the runtime/ offsets.

**Expected:** supplied: 328820b908de8ea1ef79afa8995e302e819163d7
runtime:  8e9fd827446c24067541ac5390e6f527fb5947bb

### analysis: Running it

Requirements: Linux x86-64, Python 3.10+, venv/pip. Optional Docker mode (needs network to build the pinned image):

```bash
make setup                 # venv + pwntools
make check                 # offline integrity + structural verification

# Local: packaged binary with the correct runtime libc
.venv/bin/python exploit.py --retry

# Automated proof (success marker: TETO_EXPLOIT_DONE)
.venv/bin/python exploit.py --retry --no-interactive --command 'echo PWNED; id'

# Remote service (per-instance host/port from the platform)
.venv/bin/python exploit.py --remote HOST:PORT --retry
```

### analysis: Running it (command 2)

Requirements: Linux x86-64, Python 3.10+, venv/pip. Optional Docker mode (needs network to build the pinned image):

```bash
make docker-up
.venv/bin/python exploit.py --docker --retry
make docker-down
```

### flag_recovery: Flag retrieval

Perform the documented Flag retrieval step.

Documented artifact:
GAME OVER
PWNED

EXPLOIT_DONE

### analysis: Directory layout

Regenerating the plans is optional and CPU/memory-intensive (make planners); the precomputed plans are checked in and are what the exploit uses.

Documented artifact:
pwn/teto/
├── exploit.py            self-contained final exploit
├── Makefile              setup / check / local / docker / planners
├── requirements.txt      pwntools
├── SHA256SUMS            integrity manifest
├── challenge/            original ELF + source + SUPPLIED (mismatched) libc + Docker recipe
├── runtime/              libc + loader actually used by Docker/remote (exploit uses these)
├── plans/               deterministic Tetris plans (pieces 0..8405 and 8407..19999)
└── tools/
    ├── verify_bundle.py  offline integrity/structure checks
    ├── plan_exploit.cpp  first-plan beam-search generator
    └── plan_session.cpp  later-session beam-search generator

## Lessons Learned

- A single y == -1 off-by-one becomes a repeatable OR-only one-bit stack write.
- A mutable width field turns both the write range and the renderer read range
- Unseeded rand() makes an arbitrarily long game perfectly predictable — pre-plan
- With a severely limited primitive, reuse existing stack pointers: a leave; ret
- Always confirm the runtime libc, even when the first leaked offsets coincidentally

## Source

- Repository: `hax1ng/blackhat-mea-quals-2026`
- Path: `pwn/teto/README.md`
- Commit: `1b4472013226659ef685fbadc3dcae05652aaf3c`
- URL: https://github.com/hax1ng/blackhat-mea-quals-2026/blob/1b4472013226659ef685fbadc3dcae05652aaf3c/pwn/teto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
