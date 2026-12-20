# snake ladders

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C55FB43F43EC05D3`
> Repository: buetsec/Intra-CTF-2025
> Original path: pwn/snake_ladders/dockerfile/snake_ladders.c
> Source: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/snake_ladders/dockerfile/snake_ladders.c
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Intra CTF 2025
**Difficulty:** 

## Description

include  include  include  include  define GOAL 100 define MAX_ROLLS 20 define BOARD_SIZE 10

## Concept

include  include  include  include  define GOAL 100 define MAX_ROLLS 20 define BOARD_SIZE 10

## Objective

Use the documented snake ladders script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- snake ladders
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  define GOAL 100 define MAX_ROLLS 20 define BOARD_SIZE 10

**Expected:** The script's inputs and assumptions match the target.

### exploitation: snake ladders

Run the documented snake ladders script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define GOAL 100
#define MAX_ROLLS 20
#define BOARD_SIZE 10

static const int snake_starts[] = {45, 58, 71, 88};
static const int snake_ends[] = {5, 26, 42, 60};
static const char *const snake_labels[] = {"S1", "S2", "S3", "S4"};
static const int ladder_starts[] = {4, 11, 27, 38};
static const int ladder_ends[] = {24, 32, 53, 74};
static const char *const ladder_labels[] = {"L1", "L2", "L3", "L4"};
static const int broken_bridge_positions[] = {95, 96, 97, 98, 99};
static const size_t snake_count = sizeof(snake_starts) / sizeof(snake_starts[0]);
static const size_t ladder_count = sizeof(ladder_starts) / sizeof(ladder_starts[0]);
static const size_t broken_bridge_count = sizeof(broken_bridge_positions) / sizeof(broken_bridge_positions[0]);

int player_position = 1;
int goal_reached = 0;
int rolls_count = 0;

static int find_snake_destination(int position) {
    for (size_t i = 0; i = GOAL) {
            goal_reached = 1;
            win_game();
            return 0;
        }

        printf("\nPress ENTER to roll the dice (or type 'status' for game info): ");
        char input[128];
        if (fgets(input, sizeof(input), stdin) == NULL) {
            break;
        }

        if (strncmp(input, "status", 6) == 0) {
            printf("Player position: %d (address: %p)\n", player_position, &player_position);
            printf("Goal reached flag: %d (address: %p)\n", goal_reached, &goal_reached);
            continue;
        }
        if (strncmp(input, "abort", 5) == 0 || strncmp(input, "exit", 4) == 0) {
            printf("Game aborted. See you next time!\n");
            return 0;
        }

        int roll = (rand() % 6) + 1;
        printf("You rolled a %d!\n", roll);
        int previous_position = player_position;
        player_position += roll;
        rolls_count++;

        if (is_broken_bridge(player_position)) {
            printf("The bridge at %d is broken! You stay at %d.\n", player_position, previous_position);
            player_position = previous_position;
            continue;
        }

        int ladder_destination = find_ladder_destination(player_position);
        if (ladder_destination != -1) {
            printf("Yay! You found a ladder! Jump to %d!\n", ladder_destination);
            player_position = ladder_destination;
        }

        int snake_destination = find_snake_destination(player_position);
        if (snake_destination != -1) {
            printf("Oh no! You hit a snake! Back to %d!\n", snake_destination);
            player_position = snake_destination;
        }
    }

    printf("\nGame Over! You ran out of rolls.\n");
    printf("Final position: %d\n", player_position);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `buetsec/Intra-CTF-2025`
- Path: `pwn/snake_ladders/dockerfile/snake_ladders.c`
- Commit: `0281161ef26d339fd4eb90100d3d3f27362dc30e`
- URL: https://github.com/buetsec/Intra-CTF-2025/blob/0281161ef26d339fd4eb90100d3d3f27362dc30e/pwn/snake_ladders/dockerfile/snake_ladders.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
