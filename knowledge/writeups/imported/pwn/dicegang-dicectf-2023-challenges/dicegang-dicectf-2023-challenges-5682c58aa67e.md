# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E485EC216F99ED4A`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: pwn/term-zelda/src/main.c
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/pwn/term-zelda/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

include "room.h" include "tile.h" include  include  include  include  include  include  define DEBUG 1

## Concept

include "room.h" include "tile.h" include  include  include  include  include  include  define DEBUG 1

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include "room.h" include "tile.h" include  include  include  include  include  include  define DEBUG 1

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include "room.h"
#include "tile.h"
#include 
#include 
#include 
#include 
#include 
#include 

#define DEBUG 1

int player_characters[] = {'^', '>', 'v', 'spawn;
        player.direction = room->direction;
    }
    player.previous_room.direction = saved_direction;
    player.previous_room.pos = saved_pos;
    player.previous_room.room_idx = player.room_idx;
    player.room_idx = room_idx;
}

void move_checked(direction_t direction, int room_idx)
{
    int *coords = direction_to_coords[direction];
    int x = coords[0];
    int y = coords[1];

    tile_t *next_tile = &rooms[room_idx].tiles[player.pos.y + y][player.pos.x + x];
    // nice try wall clippers :sunglasses:
    if (next_tile->type == WALL || on_tile->type == WALL)
    {
        return;
    }
    player.pos.x += x;
    player.pos.y += y;
}

void keypress(int ch, int room_idx)
{
    switch (ch)
    {
    case KEY_DOWN:;
        move_checked(player.direction = SOUTH, room_idx);
        break;
    case KEY_UP:
        move_checked(player.direction = NORTH, room_idx);
        break;
    case KEY_LEFT:
        move_checked(player.direction = WEST, room_idx);
        break;
    case KEY_RIGHT:
        move_checked(player.direction = EAST, room_idx);
        break;
    case 'q':
        endwin();
        exit(0);
        break;
    case 'p':
    {
        on_tile->type = COIN;
        on_tile->pile.coins = player.coins;
        player.coins = 0;
        break;
    }
    case 'g':
    {
        if (on_tile->type == COIN)
        {
            player.coins += on_tile->pile.coins;
            on_tile->byte = 0;
        }
        break;
    }
    // reset the player
    case 'r':
    {
        player.pos = rooms[0].spawn;
        player.direction = rooms[0].direction;
        player.previous_room.room_idx = -1;
        player.coins = 0;
        player.room_idx = 0;
        break;
    }
    default:
        break;
    }
}

void draw_walls(point_t room_start)
{
    attron(COLOR_PAIR(COLOR_MAGENTA));
    for (int i = 0; i type == GATE)
        {
            enter_room(on_tile->gate.to);
        }
        draw_walls(room_start);

        // render tiles
        room_t *room = &rooms[player.room_idx];
        for (int i = 0; i tiles[i][j];
                int color = COLOR_PAIR(tile->style.fg + (tile->type != WALL ? (tile->style.bg * 8) : 0));
                attron(color);
                switch (tile->type)
                {
                case FLOOR:
                    addch(' ');
                    break;
                case WALL:
                    addch(wall_characters[tile->wall.idx]);
                    break;
                case GATE:
                    addch(ACS_DIAMOND);
                    break;
                case COIN:
                    addch(ACS_DEGREE);
                    break;
                }
                attroff(color);
            }
        }

        attron(COLOR_PAIR(COLOR_WHITE));

        move(room_start.y - 1, room_start.x);
        printw("room %ld", player.room_idx);

        move(room_start.y + ROOM_HEIGHT, room_start.x);
        addstr("term-zelda");

        move(room_start.y + ROOM_HEIGHT + 2, room_start.x);
        addstr(" [p]ut    [g]et ");
        move(room_start.y + ROOM_HEIGHT + 3, room_start.x);
        addstr(" [r]eset  [q]uit ");

#if DEBUG
        char *directions[] = {"NORTH", "EAST", "SOUTH", "WEST"};

        move(room_start.y - 1, room_start.x + ROOM_WIDTH + 2);
        printw("x: %d, y: %d    ", player.pos.x, player.pos.y);
        move(room_start.y, room_start.x + ROOM_WIDTH + 2);
        printw("direction: %d (%s)    ", player.direction, directions[player.direction]);

        move(room_start.y + 2, room_start.x + ROOM_WIDTH + 2);
        printw("last_x: %d, last_y: %d    ", player.previous_room.pos.x, player.previous_room.pos.y);
        move(room_start.y + 3, room_start.x + ROOM_WIDTH + 2);
        printw("last_direction: %s    ", directions[player.previous_room.direction]);

        move(room_start.y + 4, room_start.x + ROOM_WIDTH + 2);
        printw("room_idx: %d    ", player.previous_room.room_idx);
        move(room_start.y + 5, room_start.x + ROOM_WIDTH + 2);
        printw("tile_addr: %p    ", on_tile);

#endif

        attroff(COLOR_PAIR(COLOR_WHITE));

        attron(COLOR_PAIR(COLOR_YELLOW));

        move(room_start.y - 1, room_start.x + 13);
        printw("%xc", player.coins);

        attroff(COLOR_PAIR(COLOR_YELLOW));

        // draw player
        move(room_start.y + player.pos.y, room_start.x + player.pos.x);
        attron(COLOR_PAIR(COLOR_CYAN));
        addch(player_characters[player.direction]);
        attroff(COLOR_PAIR(COLOR_CYAN));

        refresh();
    }
}

// this is not necessary, but since the challenge is already very long :D
void open_flag()
{
    for (int i = 0; i < 10; i++)
        printf("%d", open("flag.txt", O_RDONLY));
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `pwn/term-zelda/src/main.c`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/pwn/term-zelda/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
