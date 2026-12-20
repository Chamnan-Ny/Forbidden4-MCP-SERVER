# ono4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E2A30261E95BDEB`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: rev/ono/ono4.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono4.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

include  define BIT(n, i) (((n) >> (i)) & 1)

## Concept

include  define BIT(n, i) (((n) >> (i)) & 1)

## Objective

Use the documented ono4 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ono4
- reverse_engineering

## Tools

netcat

## Phases

### analysis: Review the documented script

include  define BIT(n, i) (((n) >> (i)) & 1)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ono4

Run the documented ono4 script with challenge-specific values.

```c
#include 

#define BIT(n, i) (((n) >> (i)) & 1)

unsigned char grid[] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 7, 0, 0, 3, 0, 0, 4, 0, 0, 0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0};
int offs[4][2] = {
    {1, 0},
    {-1, 0},
    {0, 1},
    {0, -1}
};

int ff(unsigned long long solve, int i, unsigned long long* seen) {
    *seen |= 1ULL = 0 && nr = 0 && nc  0 && ff(solve, blackInd, &seen) != blackCount) {
        puts("oño.");
        return 1;
    }
    for (int i = 0; i < 64; i ++) {
        seen = 0;
        if (grid[i] && (!BIT(solve, i) || ff(solve, i, &seen) != grid[i])) {
            puts("oño.");
            return 1;
        }
    }
    puts("You've diced the oño and found the flag!");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `rev/ono/ono4.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/ono/ono4.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
