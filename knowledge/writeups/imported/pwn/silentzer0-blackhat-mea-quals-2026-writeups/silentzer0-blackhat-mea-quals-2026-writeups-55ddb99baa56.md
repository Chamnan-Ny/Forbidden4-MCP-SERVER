# teto — Black Hat MEA Quals 2026 · pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3C2D4A0F136584A`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: pwn/teto/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/teto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

Protections — everything on: The flag placement is the first hint about what's expected of us: The filename is the md5 of the flag's own content, so it cannot be guessed. A file-read primitive against a fixed path is useless — we need code execution and a directory listing. That rules out "leak the flag with the render bug" style solutions early and sets the bar at *shell*.

## Concept

Protections — everything on: The flag placement is the first hint about what's expected of us: The filename is the md5 of the flag's own content, so it cannot be guessed. A file-read primitive against a fixed path is useless — we need code execution and a directory listing. That rules out "leak the flag with the render bug" style solutions early and sets the bar at *shell*.

## Objective

Reproduce the documented solution for teto — Black Hat MEA Quals 2026 · pwn and recover the flag.

## Prerequisites

- Install: pip install pwntools # only dependency

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The challenge
- The challenge (command 2)
- The challenge (command 3)
- Recon

## Tools

python, pwntools, gdb, file, docker

## Phases

### analysis: The challenge

Protections — everything on: The flag placement is the first hint about what's expected of us: The filename is the md5 of the flag's own content, so it cannot be guessed. A file-read primitive against a fixed path is useless — we need code execution and a directory listing. That rules out "leak the flag with the render bug" style solutions early and sets the bar at *shell*.

Documented artifact:
teto/
├── Dockerfile      ubuntu:24.04 (pinned digest) + pwn.red/jail
├── compose.yml     port 5000, 1 GB, 0.25 cpu
├── teto            ELF64 PIE, dynamically linked, not stripped, WITH DWARF
└── teto.c          full source (13 KB)

### analysis: The challenge (command 2)

Protections — everything on: The flag placement is the first hint about what's expected of us: The filename is the md5 of the flag's own content, so it cannot be guessed. A file-read primitive against a fixed path is useless — we need code execution and a directory listing. That rules out "leak the flag with the render bug" style solutions early and sets the bar at *shell*.

Documented artifact:
Arch:     amd64-64-little
RELRO:    Full RELRO
Stack:    Canary found
NX:       NX enabled
PIE:      PIE enabled

### analysis: The challenge (command 3)

Protections — everything on: The flag placement is the first hint about what's expected of us: The filename is the md5 of the flag's own content, so it cannot be guessed. A file-read primitive against a fixed path is useless — we need code execution and a directory listing. That rules out "leak the flag with the render bug" style solutions early and sets the bar at *shell*.

Documented artifact:
RUN echo "<REDACTED_FLAG>" > /flag.txt \
 && mv /flag.txt /flag-$(md5sum /flag.txt | awk '{print $1}').txt

### recon: Recon

A 10×20 Tetris, bit-packed at 2 bytes per row: Keys: a/d move, s soft-drop, w rotate, space/. hard-drop. Gravity ticks every 500 ms; input is drained in an inner loop, so a burst of keystrokes is processed atomically between two gravity ticks — a detail that matters a lot later. And the single most useful line in the whole program: srand() is never called, so glibc seeds with 1 and the entire piece sequence is fixed: Every game, every instance, forever. I reimplemented glibc's TYPE_3 generator i

```c
#define WIDTH 10
#define HEIGHT 20
#define ROW_BYTES ((WIDTH + 7u) / 8u)      /* 2 */
#define STAGE_BYTES (HEIGHT * ROW_BYTES)   /* 40 */

typedef struct {          /* offset */
    uint32_t score;       /*  +0    */
    uint16_t height;      /*  +4    always 20                      */
    uint16_t width;       /*  +6    <-- the whole exploit hinges here */
    uint8_t  stage[40];   /*  +8                                   */
} Game;                   /* sizeof = 48 */
```

### recon: Recon (command 2)

A 10×20 Tetris, bit-packed at 2 bytes per row: Keys: a/d move, s soft-drop, w rotate, space/. hard-drop. Gravity ticks every 500 ms; input is drained in an inner loop, so a burst of keystrokes is processed atomically between two gravity ticks — a detail that matters a lot later. And the single most useful line in the whole program: srand() is never called, so glibc seeds with 1 and the entire piece sequence is fixed: Every game, every instance, forever. I reimplemented glibc's TYPE_3 generator i

```c
static int next_kind(void) { return rand() % 7; }
```

### recon: Recon (command 3)

A 10×20 Tetris, bit-packed at 2 bytes per row: Keys: a/d move, s soft-drop, w rotate, space/. hard-drop. Gravity ticks every 500 ms; input is drained in an inner loop, so a burst of keystrokes is processed atomically between two gravity ticks — a detail that matters a lot later. And the single most useful line in the whole program: srand() is never called, so glibc seeds with 1 and the entire piece sequence is fixed: Every game, every instance, forever. I reimplemented glibc's TYPE_3 generator i

Documented artifact:
O Z T J O S S T O S T J L Z L I S O T T S I J T T J J L O J J I S J S T O I T T O ...
                              ^ index 15 = first I piece

### analysis: Bug 1 — `set_cell()` accepts `y == -1`

With y == -1 the write lands at stage[-2 + (x>>3)]. For x in 0..15 that is stage[-2] / stage[-1] — i.e. Game.width itself. Bootstrap.

```c
static void set_cell(Game *g, int x, int y) {
    if (x = g->width) return;   /* = (int)g->height) return;

    int stride = (int)ROW_BYTES;           /* constant 2, NOT stride_bytes() */
    int idx = y * stride + (x >> 3);       /* y = -1  ->  idx = -2 + (x>>3) */
    g->stage[idx] |= (uint8_t)(1u << (x & 7));
}
```

### analysis: Bug 2 — `collides()` uses `g->width` above the ceiling

While a piece is entirely above the board, its horizontal bound is the *corrupted* width. Grow width and a piece can walk arbitrarily far right — and every column it reaches becomes a byte offset the first bug can write to.

```c
if (y = g->width) return 1;   /* corrupted width, not WIDTH */
} else if (x >= (int)WIDTH) {
    return 1;
}
```

### analysis: Bug 3 — the renderer strides by `width`

Row y of the drawn screen reads stage[y*stride …]. Corrupt width and the board you see on screen is really stack memory, one #/. per bit, guarded only by y*stride < 4096.

```c
static size_t stride_bytes(const Game *g) { return ((size_t)g->width + 7u) / 8u; }

static int get_cell(const Game *g, int x, int y) {
    size_t idx = (size_t)y * stride_bytes(g) + (size_t)(x >> 3);
    return (g->stage[idx] >> (x & 7)) & 1;
}
```

### analysis: Primitive 1 — the arbitrary bit write

Bugs 1+2 give the write, but only one code path can lock a piece while it is still above the board — the "tall entry kick" in rotate_piece(): and in the key handler: Three conditions: 1. p->y < 0 — the piece must still be above the board. 2. piece_tall(d) — the *new* rotation must occupy row 3 of its 4×4 box. I checked all 28 patterns: only the vertical I qualifies. 3. top_pressure(g) — ≥ 60 occupied cells. It sets a static int ceiling_pressure which latches forever (only game_init() clears it).

```c
static const Kick tall_entry_kicks[] = {{0,-2},{-1,-2},{1,-2},{0,0},{-1,0},{1,0}};

int entry_kick = p->y < 0 && piece_tall(d) && top_pressure(g);
...
if (entry_kick && table[i].dy < 0) return MOVE_LOCK;
```

### analysis: Primitive 1 — the arbitrary bit write (command 2)

Bugs 1+2 give the write, but only one code path can lock a piece while it is still above the board — the "tall entry kick" in rotate_piece(): and in the key handler: Three conditions: 1. p->y < 0 — the piece must still be above the board. 2. piece_tall(d) — the *new* rotation must occupy row 3 of its 4×4 box. I checked all 28 patterns: only the vertical I qualifies. 3. top_pressure(g) — ≥ 60 occupied cells. It sets a static int ceiling_pressure which latches forever (only game_init() clears it).

```c
case 'w': case KEY_UP:
    if (rotate_piece(g, p) == MOVE_LOCK) { lock_piece(g, p); locked = 1; }
```

### analysis: Primitive 1 — the arbitrary bit write (command 3)

Bugs 1+2 give the write, but only one code path can lock a piece while it is still above the board — the "tall entry kick" in rotate_piece(): and in the key handler: Three conditions: 1. p->y x + 1                 (the vertical I's single column)
offset = (x_cell >> 3) - 2        (byte, relative to stage)
bit    = x_cell & 7
=> x_cell = 8*(offset + 2) + bit

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `pwn/teto/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/teto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
