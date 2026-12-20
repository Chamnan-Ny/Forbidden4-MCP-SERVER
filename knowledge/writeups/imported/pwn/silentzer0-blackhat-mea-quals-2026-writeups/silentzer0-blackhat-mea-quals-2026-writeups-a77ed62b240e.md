# teto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-452FCBFA546606CB`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: pwn/teto/challenge-files/teto.c
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/teto/challenge-files/teto.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include  define ERR (-1) define KEY_LEFT  1001 define KEY_RIGHT 1002 define KEY_UP    1003 define KEY_DOWN  1004 define WIDTH   10u define HEIGHT  20u define VIEW_COLS 80u define VIEW_ROWS 20u define VIEW_READ_BYTES 4096u define FALL_USEC 500000LL define INPUT_POLL_USEC 40000 define ROW_BYTES            ((WIDTH + 7u) / 8u) define STAGE_BYTES          (HEIGHT * ROW_BYTES) define PIECE_KINDS 7 define PIECE_ROTS  4 define PIECE_SIDE  4

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include  define ERR (-1) define KEY_LEFT  1001 define KEY_RIGHT 1002 define KEY_UP    1003 define KEY_DOWN  1004 define WIDTH   10u define HEIGHT  20u define VIEW_COLS 80u define VIEW_ROWS 20u define VIEW_READ_BYTES 4096u define FALL_USEC 500000LL define INPUT_POLL_USEC 40000 define ROW_BYTES            ((WIDTH + 7u) / 8u) define STAGE_BYTES          (HEIGHT * ROW_BYTES) define PIECE_KINDS 7 define PIECE_ROTS  4 define PIECE_SIDE  4

## Objective

Use the documented teto script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- teto
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include  define ERR (-1) define KEY_LEFT  1001 define KEY_RIGHT 1002 define KEY_UP    1003 define KEY_DOWN  1004 define WIDTH   10u define HEIGHT  20u define VIEW_COLS 80u define VIEW_ROWS 20u define VIEW_READ_BYTES 4096u define FALL_USEC 500000LL define INPUT_POLL_USEC 40000 define ROW_BYTES            ((WIDTH + 7u) / 8u) define STAGE_BYTES          (HEIGHT * ROW_BYTES) define PIECE_KINDS 7 define PIECE_ROTS  4 define PIECE_SIDE  4

**Expected:** The script's inputs and assumptions match the target.

### exploitation: teto

Run the documented teto script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define ERR (-1)
#define KEY_LEFT  1001
#define KEY_RIGHT 1002
#define KEY_UP    1003
#define KEY_DOWN  1004

#define WIDTH   10u
#define HEIGHT  20u
#define VIEW_COLS 80u
#define VIEW_ROWS 20u
#define VIEW_READ_BYTES 4096u
#define FALL_USEC 500000LL
#define INPUT_POLL_USEC 40000

#define ROW_BYTES            ((WIDTH + 7u) / 8u)
#define STAGE_BYTES          (HEIGHT * ROW_BYTES)

#define PIECE_KINDS 7
#define PIECE_ROTS  4
#define PIECE_SIDE  4

enum {
    PIECE_I = 0,
    PIECE_O = 1,
    PIECE_T = 2,
    PIECE_S = 3,
    PIECE_Z = 4,
    PIECE_J = 5,
    PIECE_L = 6,
};

enum {
    MOVE_BLOCKED = 0,
    MOVE_OK = 1,
    MOVE_LOCK = 2,
};

typedef struct {
    char cell[PIECE_SIDE * PIECE_SIDE];
} PieceDef;

static PieceDef pieces[PIECE_KINDS][PIECE_ROTS];
static int ceiling_pressure;

typedef struct {
    uint32_t score;
    uint16_t height;
    uint16_t width;
    uint8_t stage[STAGE_BYTES];
} Game;

typedef struct {
    int kind;
    int rot;
    int x;
    int y;
} Piece;

typedef struct {
    int dx;
    int dy;
} Kick;

static void die(const char *msg) {
    perror(msg);
    _exit(1);
}

static void set_pattern(PieceDef *p, const char *s) {
    memcpy(p->cell, s, PIECE_SIDE * PIECE_SIDE);
}

static void init_pieces(void) {
    memset(pieces, 0, sizeof(pieces));

    set_pattern(&pieces[PIECE_I][0], "####............");
    set_pattern(&pieces[PIECE_I][1], ".#...#...#...#..");
    set_pattern(&pieces[PIECE_I][2], "####............");
    set_pattern(&pieces[PIECE_I][3], ".#...#...#...#..");

    for (int r = 0; r = PIECE_SIDE || y = PIECE_SIDE) return 0;
    return d->cell[y * PIECE_SIDE + x] == '#';
}

static int piece_width(const PieceDef *d) {
    int max_x = -1;
    for (int y = 0; y  max_x) max_x = x;
        }
    }
    return max_x >= 0 ? max_x + 1 : 1;
}

static int piece_tall(const PieceDef *d) {
    for (int x = 0; x width + 7u) / 8u;
}

static int stage_cell(const Game *g, int x, int y) {
    if (x = (int)WIDTH || y = (int)HEIGHT) return 0;
    size_t idx = (size_t)y * ROW_BYTES + (size_t)(x >> 3);
    return (g->stage[idx] >> (x & 7)) & 1;
}

static int get_cell(const Game *g, int x, int y) {
    if (x = g->width || (uint32_t)y >= g->height) return 0;
    size_t idx = (size_t)y * stride_bytes(g) + (size_t)(x >> 3);
    return (g->stage[idx] >> (x & 7)) & 1;
}

static void set_cell(Game *g, int x, int y) {
    if (x = g->width) return;
    if (y >= (int)g->height) return;

    int stride = (int)ROW_BYTES;
    int idx = y * stride + (x >> 3);
    g->stage[idx] |= (uint8_t)(1u score = 0;
    g->width = (uint16_t)WIDTH;
    g->height = (uint16_t)HEIGHT;
    ceiling_pressure = 0;
}

static int top_pressure(const Game *g) {
    int occupied = 0;
    for (int y = 0; y > 3);
            occupied += (g->stage[idx] >> (x & 7)) & 1;
        }
    }
    if (occupied >= 60) ceiling_pressure = 1;
    return ceiling_pressure;
}

static int collides(const Game *g, const Piece *p, int nx, int ny, int nrot) {
    const PieceDef *d = piece_def(p->kind, nrot);
    for (int yy = 0; yy = g->width) return 1;
            } else if (x >= (int)WIDTH) {
                return 1;
            }
            if (y >= (int)HEIGHT) return 1;
            if (y >= 0 && stage_cell(g, x, y)) return 1;
        }
    }
    return 0;
}

static void lock_piece(Game *g, const Piece *p) {
    const PieceDef *d = piece_def(p->kind, p->rot);
    for (int yy = 0; yy x + xx, p->y + yy);
        }
    }
}

static int row_full(const Game *g, int y) {
    if (y = (int)HEIGHT) return 0;
    for (int x = 0; x = (int)HEIGHT) return;
    size_t stride = stride_bytes(g);
    uint8_t *base = g->stage;
    memmove(base + stride, base, (size_t)y * stride);
    memset(base, 0, stride);
}

static void clear_lines(Game *g) {
    int cleared = 0;
    for (int y = 0; y score += (uint32_t)(cleared * cleared * 100);
}

static int next_kind(void) {
    return rand() % PIECE_KINDS;
}

static void spawn_piece(Piece *p) {
    p->kind = next_kind();
    p->rot = 0;
    const PieceDef *d = piece_def(p->kind, p->rot);
    int w = piece_width(d);

    p->x = (int)WIDTH / 2 - w / 2;
    if (p->x x = 0;
    p->y = -2;
}

static int move_piece(const Game *g, Piece *p, int dx) {
    if (!collides(g, p, p->x + dx, p->y, p->rot)) {
        p->x += dx;
        return 1;
    }
    return 0;
}

static int rotate_piece(Game *g, Piece *p) {
    int nr = (p->rot + 1) & 3;
    const PieceDef *d = piece_def(p->kind, nr);
    static const Kick kicks[] = {
        {0, 0}, {-1, 0}, {1, 0}, {0, -1}, {-1, -1}, {1, -1},
    };
    static const Kick tall_entry_kicks[] = {
        {0, -2}, {-1, -2}, {1, -2}, {0, 0}, {-1, 0}, {1, 0},
    };

    const Kick *table = kicks;
    size_t n = sizeof(kicks) / sizeof(kicks[0]);
    int entry_kick = p->y x + table[i].dx;
        int ny = p->y + table[i].dy;
        if (collides(g, p, nx, ny, nr)) continue;
        p->x = nx;
        p->y = ny;
        p->rot = nr;
        if (entry_kick && table[i].dy x, p->y, p->rot)) return -1;
    if (!collides(g, p, p->x, p->y + 1, p->rot)) {
        p->y++;
        return 0;
    }
    if (p->y x, p->y, p->rot)) return -1;
    while (p->y + 1 x, p->y + 1, p->rot)) p->y++;
    if (p->y kind, p->rot);
    for (int yy = 0; yy x + xx;
            int py = p->y + yy;
            if (py == y && px >= 0 && (uint32_t)px  g->width) usable_cols = g->width;

    char *line = malloc((size_t)usable_cols + 1);
    if (!line) die("malloc");

    for (int row = 0; row = (int)g->height) break;
        int readable = (size_t)y * stride_bytes(g)  0;
            break;
        }
        case 'w': case KEY_UP:
            if (rotate_piece(g, p) == MOVE_LOCK) {
                lock_piece(g, p);
                locked = 1;
            }
            break;
        case '.': case ' ':
            topout = hard_drop(g, p)  INPUT_POLL_USEC ? INPUT_POLL_USEC : (int)remain;
        }

        int ch = live_getch_timeout(timeout_us);
        while (ch != ERR) {
            int r = handle_live_key(&game, &active, ch);
            changed = 1;
            if (r  0) next_fall = now_usec() + FALL_USEC;
            ch = live_getch_timeout(0);
        }

        if (round_over) break;

        now = now_usec();
        if (now >= next_fall) {
            int r = step_down_or_lock(&game, &active);
            if (r  0) lock_spawn_next(&active);
            changed = 1;
            next_fall = now_usec() + FALL_USEC;
        }

        if (changed) draw_live(&game, &active);
    }

    terminal_stop();
    puts("GAME OVER");
}

int main(void) {
    init_pieces();
    play_session_live();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `pwn/teto/challenge-files/teto.c`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/teto/challenge-files/teto.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
