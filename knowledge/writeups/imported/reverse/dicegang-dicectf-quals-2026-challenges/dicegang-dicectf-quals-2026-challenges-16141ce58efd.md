# user

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-231EC7B7AA46AD2F`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: rev/explorer/rootfs/user.c
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/explorer/rootfs/user.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  define CHAL_IOC_MAGIC ('d') define CHAL_FLAG_LEN 64 define CHAL_GET_SEED _IOR(CHAL_IOC_MAGIC, 0x80, uint32_t) define CHAL_GET_X _IOR(CHAL_IOC_MAGIC, 0x81, uint32_t) define CHAL_GET_Y _IOR(CHAL_IOC_MAGIC, 0x82, uint32_t) define CHAL_GET_Z _IOR(CHAL_IOC_MAGIC, 0x83, uint32_t) define CHAL_GET_STEPS _IOR(CHAL_IOC_MAGIC, 0x84, uint32_t) define CHAL_GET_STATE _IOR(CHAL_IOC_MAGIC, 0x85, uint32_t) define CHAL_GET_EXITS _IOR(CHAL_IOC_MAGIC, 0x86, uint32_t) define CHAL_GET_FLAG _IOR(CHAL_IOC_MAGIC, 0x87, char[CHAL_FLAG_LEN]) define CHAL_MOVE _IOW(CHAL_IOC_MAGIC, 0x88, uint32_t) define CHAL_RESET _IO(CHAL_IOC_MAGIC, 0x89)

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  define CHAL_IOC_MAGIC ('d') define CHAL_FLAG_LEN 64 define CHAL_GET_SEED _IOR(CHAL_IOC_MAGIC, 0x80, uint32_t) define CHAL_GET_X _IOR(CHAL_IOC_MAGIC, 0x81, uint32_t) define CHAL_GET_Y _IOR(CHAL_IOC_MAGIC, 0x82, uint32_t) define CHAL_GET_Z _IOR(CHAL_IOC_MAGIC, 0x83, uint32_t) define CHAL_GET_STEPS _IOR(CHAL_IOC_MAGIC, 0x84, uint32_t) define CHAL_GET_STATE _IOR(CHAL_IOC_MAGIC, 0x85, uint32_t) define CHAL_GET_EXITS _IOR(CHAL_IOC_MAGIC, 0x86, uint32_t) define CHAL_GET_FLAG _IOR(CHAL_IOC_MAGIC, 0x87, char[CHAL_FLAG_LEN]) define CHAL_MOVE _IOW(CHAL_IOC_MAGIC, 0x88, uint32_t) define CHAL_RESET _IO(CHAL_IOC_MAGIC, 0x89)

## Objective

Use the documented user script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- user
- reverse_engineering
- Node.js

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  define CHAL_IOC_MAGIC ('d') define CHAL_FLAG_LEN 64 define CHAL_GET_SEED _IOR(CHAL_IOC_MAGIC, 0x80, uint32_t) define CHAL_GET_X _IOR(CHAL_IOC_MAGIC, 0x81, uint32_t) define CHAL_GET_Y _IOR(CHAL_IOC_MAGIC, 0x82, uint32_t) define CHAL_GET_Z _IOR(CHAL_IOC_MAGIC, 0x83, uint32_t) define CHAL_GET_STEPS _IOR(CHAL_IOC_MAGIC, 0x84, uint32_t) define CHAL_GET_STATE _IOR(CHAL_IOC_MAGIC, 0x85, uint32_t) define CHAL_GET_EXITS _IOR(CHAL_IOC_MAGIC, 0x86, uint32_t) define CHAL_GET_FLAG _IOR(CHAL_IOC_MAGIC, 0x87, char[CHAL_FLAG_LEN]) define CHAL_MOVE _IOW(CHAL_IOC_MAGIC, 0x88, uint32_t) define CHAL_RESET _IO(CHAL_IOC_MAGIC, 0x89)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: user

Run the documented user script with challenge-specific values.

```c
#define _GNU_SOURCE

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define CHAL_IOC_MAGIC ('d')
#define CHAL_FLAG_LEN 64

#define CHAL_GET_SEED _IOR(CHAL_IOC_MAGIC, 0x80, uint32_t)
#define CHAL_GET_X _IOR(CHAL_IOC_MAGIC, 0x81, uint32_t)
#define CHAL_GET_Y _IOR(CHAL_IOC_MAGIC, 0x82, uint32_t)
#define CHAL_GET_Z _IOR(CHAL_IOC_MAGIC, 0x83, uint32_t)
#define CHAL_GET_STEPS _IOR(CHAL_IOC_MAGIC, 0x84, uint32_t)
#define CHAL_GET_STATE _IOR(CHAL_IOC_MAGIC, 0x85, uint32_t)
#define CHAL_GET_EXITS _IOR(CHAL_IOC_MAGIC, 0x86, uint32_t)
#define CHAL_GET_FLAG _IOR(CHAL_IOC_MAGIC, 0x87, char[CHAL_FLAG_LEN])
#define CHAL_MOVE _IOW(CHAL_IOC_MAGIC, 0x88, uint32_t)
#define CHAL_RESET _IO(CHAL_IOC_MAGIC, 0x89)

enum {
    STATE_PLAYING = 0,
    STATE_WON = 1,
    STATE_LOST = 2,
};

enum {
    DIR_NORTH = 0,
    DIR_EAST = 1,
    DIR_SOUTH = 2,
    DIR_WEST = 3,
    DIR_UP = 4,
    DIR_DOWN = 5,
};

enum {
    CELL_UNKNOWN = 0,
    CELL_SAFE = 1,
    CELL_SPIKE = 2,
};

typedef struct {
    uint8_t kind;
    uint8_t exits_known;
    uint8_t exits; // bit0=N bit1=E bit2=S bit3=W bit4=U bit5=D
} cell_t;

static size_t g_sx, g_sy, g_sz;
static cell_t *g_map;

static int cur_x, cur_y, cur_z;

static const int DX[6] = {0, 1, 0, -1, 0, 0};
static const int DY[6] = {-1, 0, 1, 0, 0, 0};
static const int DZ[6] = {0, 0, 0, 0, 1, -1};

static inline size_t idx_of(int x, int y, int z) {
    return ((size_t)z * g_sy + (size_t)y) * g_sx + (size_t)x;
}

static inline bool in_bounds(int x, int y, int z) {
    return x >= 0 && y >= 0 && z >= 0 && (size_t)x = 0) {
        int cur = target;
        while (cur != start) {
            int p = parent[cur];
            if (p  16 || sy  16 || sz  16) {
        fprintf(stderr, "unexpected maze dimensions: %" PRIu32 "x%" PRIu32 "x%" PRIu32 "\n", sx, sy,
                sz);
        close(fd);
        return 1;
    }

    g_sx = sx;
    g_sy = sy;
    g_sz = sz;
    g_map = calloc(g_sx * g_sy * g_sz, sizeof(cell_t));
    if (!g_map) {
        perror("calloc map");
        close(fd);
        return 1;
    }

    cur_x = 0;
    cur_y = 0;
    cur_z = 0;

    printf("seed=0x%08" PRIx32 " dims=%zux%zux%zu\n", seed, g_sx, g_sy, g_sz);

    for (int iter = 0; iter = 0 &&
            in_bounds(cur_x + DX[dir], cur_y + DY[dir], cur_z + DZ[dir])) {
            cur_x += DX[dir];
            cur_y += DY[dir];
            cur_z += DZ[dir];
        }
    }

    fprintf(stderr, "solver exceeded iteration budget\n");
    free(g_map);
    close(fd);
    return 3;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `rev/explorer/rootfs/user.c`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/explorer/rootfs/user.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
