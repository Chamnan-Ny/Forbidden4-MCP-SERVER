# dev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28FB5F9732CDC2DF`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/beginners/babypwn/dev/main.c
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babypwn/dev/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define BOARD_SIZE 10 define SHIP_COUNT 5 define EMPTY 0 define SHIP 1 define HIT 2 define MISS 3

## Concept

include  include  include  include  include  include  include  define BOARD_SIZE 10 define SHIP_COUNT 5 define EMPTY 0 define SHIP 1 define HIT 2 define MISS 3

## Objective

Use the documented dev script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- dev
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define BOARD_SIZE 10 define SHIP_COUNT 5 define EMPTY 0 define SHIP 1 define HIT 2 define MISS 3

**Expected:** The script's inputs and assumptions match the target.

### exploitation: dev

Run the documented dev script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define BOARD_SIZE 10
#define SHIP_COUNT 5

typedef struct {
    int size;
    int hits;
    char name[20];
} Ship;

#define EMPTY 0
#define SHIP 1
#define HIT 2
#define MISS 3

void win();

void init_board(uint8_t board[BOARD_SIZE][BOARD_SIZE]) {
    for (int i = 0; i  BOARD_SIZE) return 0;
        for (int i = 0; i  BOARD_SIZE) return 0;
        for (int i = 0; i  255) {
        printf("Invalid range! Using default 'X' mark.\n");
        hit_mark = 'X';
    } else {
        hit_mark = (uint8_t)temp_hit_mark;
    }
    
    printf("Using HIT mark: %c (ASCII %d)\n\n", hit_mark, hit_mark);
    
    init_board(board);
    place_ships_randomly(board, ships);
    
    while (shots < max_shots && !all_ships_sunk(ships)) {
        display_board(board, 0, hit_mark);
        
        printf("Shots remaining: %d\n", max_shots - shots);
        printf("Enter coordinates (row col): ");
        
        int row, col;
        if (scanf("%d %d", &row, &col) != 2) {
            printf("Invalid input! Please enter two numbers.\n");
            while (getchar() != '\n');
            continue;
        }
        
        if (process_shot(board, ships, row, col, hit_mark)) {
            shots++;
        }
        
        printf("\n");
    }
    
    if (all_ships_sunk(ships)) {
        printf("🎉 CONGRATULATIONS! You sunk all ships!\n");
        printf("You won in %d shots!\n", shots);
        win();
    } else {
        printf("💥 GAME OVER! You ran out of shots.\n");
        printf("Here's where the ships were:\n");
        display_board(board, 1, hit_mark);
    }
}

int main() {
    game();
    return 0;
}

void win() {
    system("cat ./flag.txt");
};
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/beginners/babypwn/dev/main.c`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babypwn/dev/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
