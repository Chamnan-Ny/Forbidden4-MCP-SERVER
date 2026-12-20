# gameboard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A92DCD5B6031D973`
> Repository: BSidesSF/ctf-2024-release
> Original path: slay-the-spider/challenge/src/gameboard.c
> Source: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/slay-the-spider/challenge/src/gameboard.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2024 Release
**Difficulty:** 

## Description

include  include  include  include "gameboard.h" ifdef CHEAT endif ifdef CHEAT endif

## Concept

include  include  include  include "gameboard.h" ifdef CHEAT endif ifdef CHEAT endif

## Objective

Use the documented gameboard script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- gameboard
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "gameboard.h" ifdef CHEAT endif ifdef CHEAT endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: gameboard

Run the documented gameboard script with challenge-specific values.

```c
#include 
#include 
#include 

#include "gameboard.h"

gameboard_t *gameboard_create(grid_t rows, grid_t cols, char fun) {
  gameboard_t *gameboard = (gameboard_t*) malloc(sizeof(gameboard_t));
  memset(gameboard, 0, sizeof(gameboard_t));
  gameboard->fun = fun;
  gameboard->rows = rows;
  gameboard->cols = cols;
  gameboard->data = malloc((rows * cols) / 4);
  memset(gameboard->data, 0, (rows * cols) / 4);

#ifdef CHEAT
  printf("HINT: data address = %p\n", gameboard->data);
#endif

  return gameboard;
}

state_t gameboard_get(gameboard_t *gameboard, grid_t row, grid_t col) {
  grid_t cell = ((row * gameboard->cols) + col) / 4;
  uint8_t pos = ((row * gameboard->cols) + col) & 0b011;

#ifdef CHEAT
  printf("HINT: cell = %08x // %d => %p // %s\n", cell, pos, &gameboard->data[cell], &gameboard->data[cell]);
#endif

  return (gameboard->data[cell] >> (2 * pos)) & 0x03;
}

#ifdef CHEAT
state_t gameboard_get_quiet(gameboard_t *gameboard, grid_t row, grid_t col) {
  grid_t cell = ((row * gameboard->cols) + col) / 4;
  uint8_t pos = ((row * gameboard->cols) + col) & 0b011;

  return (gameboard->data[cell] >> (2 * pos)) & 0x03;
}
#else
#define gameboard_get_quiet(a,b,c) gameboard_get(a,b,c)
#endif

void gameboard_set(gameboard_t *gameboard, grid_t row, grid_t col, state_t new_state) {
  grid_t cell = ((row * gameboard->cols) + col) / 4;
  uint8_t pos = ((row * gameboard->cols) + col) & 0b011;

  uint8_t *v = &(gameboard->data[cell]);

  // Unset the cell
  *v = *v & ~(0b11 rows; row++) {
    for(grid_t col = 0; col cols; col++) {
      count += ((~gameboard_get_quiet(gameboard, row, col)) >> 1) & 0x01;
    }
  }

  return count;
}

void gameboard_print(gameboard_t *gameboard, uint32_t human_score, uint32_t computer_score) {
  // gameboard_print_raw(gameboard);
  printf("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-\n");
  for(grid_t row = 0; row rows; row++) {
    for(grid_t col = 0; col cols; col++) {
      switch(gameboard_get_quiet(gameboard, row, col)) {
        case STATE_CLOSED_EMPTY:
        case STATE_CLOSED_SPIDER:
          if(gameboard->fun == 'y' || gameboard->fun == '\n')
            printf("⬜");
          else
            printf(".");

          break;

        case STATE_OPEN_SPIDER:
          if(gameboard->fun == 'y' || gameboard->fun == '\n')
            printf("🕷️");
          else
            printf("*");
          break;

        case STATE_OPEN_NO_SPIDER:
          if(gameboard->fun == 'y' || gameboard->fun == '\n')
            printf("⬛");
          else
            printf(" ");
          break;

        default:
          printf("Uh oh!\n");
          exit(1);
      }
    }
    printf("\n");
  }
  printf("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-\n");
  printf("HUMAN SCORE:    %d\n", human_score);
  printf("COMPUTER SCORE: %d\n", computer_score);
  printf("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-\n");
  printf("\n");
}

void gameboard_print_raw(gameboard_t *gameboard) {
  grid_t i;
  for(i = 0; i rows * gameboard->cols) / 4; i++) {
    printf("%02x ", gameboard->data[i]);
  }
  printf("\n");
}

void gameboard_destroy(gameboard_t *gameboard) {
  free(gameboard->data);
  free(gameboard);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2024-release`
- Path: `slay-the-spider/challenge/src/gameboard.c`
- Commit: `cec10dbf504f0ec5d92672fb51f4dc1299cdca73`
- URL: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/slay-the-spider/challenge/src/gameboard.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
