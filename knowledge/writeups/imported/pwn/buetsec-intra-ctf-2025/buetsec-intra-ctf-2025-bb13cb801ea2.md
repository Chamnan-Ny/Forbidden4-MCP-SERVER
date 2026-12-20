# maze navigator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1572D139D7718F09`
> Repository: buetsec/Intra-CTF-2025
> Original path: pwn/maze_navigator/dockerfile/maze_navigator.c
> Source: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/maze_navigator/dockerfile/maze_navigator.c
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Intra CTF 2025
**Difficulty:** 

## Description

include  include  include  define GOAL_X 5 define GOAL_Y 5 define MAX_MOVES 5 define MAZE_SIZE 8

## Concept

include  include  include  define GOAL_X 5 define GOAL_Y 5 define MAX_MOVES 5 define MAZE_SIZE 8

## Objective

Use the documented maze navigator script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- maze navigator
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  define GOAL_X 5 define GOAL_Y 5 define MAX_MOVES 5 define MAZE_SIZE 8

**Expected:** The script's inputs and assumptions match the target.

### exploitation: maze navigator

Run the documented maze navigator script with challenge-specific values.

```c
#include 
#include 
#include 

#define GOAL_X 5
#define GOAL_Y 5
#define MAX_MOVES 5
#define MAZE_SIZE 8

static const char MAZE[MAZE_SIZE][MAZE_SIZE + 1] = {
	"#.######",
	"#....#.#",
	"###.####",
	"#.#.####",
	"##.#.###",
	"..###...",
	"#.##.#.#",
	"#.###.##"
};

typedef struct {
    unsigned char x;
    unsigned char y;
    int moves;
} Player;

void print_maze(Player *player) {
    printf("\n=== MAZE NAVIGATOR ===\n");
    printf("Current Position: (%d, %d)\n", player->x, player->y);
    printf("Goal Position: (%d, %d)\n", GOAL_X, GOAL_Y);
    printf("Moves made: %d/%d\n", player->moves, MAX_MOVES);

	printf("\nLegend: #: wall, .: path, P: you, G: goal\n");
	printf("Commands: U(up), D(down), L(left), R(right), E(exit)\n\n");
	
	printf("   +");
	for (int i = 0; i x && y == player->y) ch = 'P';
			else if (x == GOAL_X && y == GOAL_Y) ch = 'G';
			printf(" %c ", ch);
		}
		printf("|\n");
	}
	printf("   +");
	for (int i = 0; i  255) {
            printf("Invalid step count! Must be 0-255\n");
            continue;
        }

		unsigned char start_x = player.x;
		unsigned char start_y = player.y;
		unsigned char temp_x = player.x;
		unsigned char temp_y = player.y;
		int wandering_the_void = 0;
		int move_failed = 0;
		for (int i = 0; i  prev_x);
			else if (direction == 'D' || direction == 'd') stepped_through_portal = (next_y  prev_y);

			if (stepped_through_portal) {
				wandering_the_void = 1;
			}

			int in_bounds = (next_x < MAZE_SIZE && next_y < MAZE_SIZE);

			if (!wandering_the_void) {
				if (in_bounds && MAZE[next_y][next_x] != '#') {
					temp_x = next_x;
					temp_y = next_y;
				} else {
					move_failed = 1;
					break;
				}
				continue;
			}

			if (in_bounds && MAZE[next_y][next_x] == '#') {
				move_failed = 1;
				break;
			}

			temp_x = next_x;
			temp_y = next_y;
		}

		if (!move_failed) {
			player.x = temp_x;
			player.y = temp_y;
		} else {
			player.x = start_x;
			player.y = start_y;
		}

        player.moves++;
    }

    printf("\nGame Over! You ran out of moves.\n");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `buetsec/Intra-CTF-2025`
- Path: `pwn/maze_navigator/dockerfile/maze_navigator.c`
- Commit: `0281161ef26d339fd4eb90100d3d3f27362dc30e`
- URL: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/maze_navigator/dockerfile/maze_navigator.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
