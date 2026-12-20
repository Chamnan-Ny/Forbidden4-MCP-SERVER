# slay the spider

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E664E5F10D5831D`
> Repository: BSidesSF/ctf-2024-release
> Original path: slay-the-spider/solution/writeup.md
> Source: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/slay-the-spider/solution/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2024 Release
**Difficulty:** 

## Description

Slay the Spider is a Minesweeper-like game where the user and computer try to uncover a spider. The challenge name and trappings are based on Slay the Spire, which is one of my favourite games. When you start the game, there are several different enemy AI options: Those are loosely based on the classes from Slay the Spire. The third - *Smarypants* - is the key. It chooses the target square based on a silly algorithm: The problem is that the human_move.row and human_move.col are set even when the move is invalid: As a result, you can choose an illegal space: But the computer will still use that: You can use that to read memory "before" the gameboard. So far I've just bruteforced the offset - I might need to add a leak which includes the flag. I'm hoping it'll be possible to reliably find the flag in memory, but I can do it against localhost pretty quickly:

## Concept

Slay the Spider is a Minesweeper-like game where the user and computer try to uncover a spider. The challenge name and trappings are based on Slay the Spire, which is one of my favourite games. When you start the game, there are several different enemy AI options: Those are loosely based on the classes from Slay the Spire. The third - *Smarypants* - is the key. It chooses the target square based on a silly algorithm: The problem is that the human_move.row and human_move.col are set even when the move is invalid: As a result, you can choose an illegal space: But the computer will still use that: You can use that to read memory "before" the gameboard. So far I've just bruteforced the offset - I might need to add a leak which includes the flag. I'm hoping it'll be possible to reliably find the flag in memory, but I can do it against localhost pretty quickly:

## Objective

Reproduce the documented solution for slay the spider and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
1: The Angry One - Plays at Random
2: Cheater Mc Cheaterly - Knows the best places to play
3: Smartypants - Uses magical super AI for the best chance of winning
4: Captain Fastidious - Is sure that playing left to right is best

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
case AI_SMART:
  // Picks the average of the human move and the last computer move
  move.row = (human_move.row + last_computer_move.row) / 2;
  move.col = (human_move.col + last_computer_move.col) / 2;
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
static move_t do_human_turn(game_t *game) {
  move_t move;

  printf("It's your (human) move!\n");
  printf("\n");
  printf("Row?\n");
  move.row = read_int();

  printf("\n");
  printf("Col?\n");
  move.col = read_int();

  if(move.row > game->gameboard->rows || move.col > game->gameboard->cols || move.row < 0 || move.col < 0) {
    printf("Select a cell that's in-bounds next time!\n");
    printf("\n");
    printf("Result: one missed turn\n");
  }

  // [...]

  return move;
}

// [...]

move_t human_move = do_human_turn(game);
// [...]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
It's your (human) move!

Row?
100000

Col?
100000
Select a cell that's in-bounds next time!

Result: one missed turn

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** It's the opponent (Smartypants) move!
COMPUTER chooses [50001, 50001] and... fish: Job 1, './slay-the-spider' terminated by signal SIGSEGV (Address boundary error)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Trying to read flag from offset -5184...
Connecting to localhost:4444...
String so far: C / ["43"]
String so far: CT / ["4354"]
String so far: CTF / ["435446"]
String so far: <REDACTED_FLAG>"4354467b"]
String so far: <REDACTED_FLAG>"4354467b74"]

## Source

- Repository: `BSidesSF/ctf-2024-release`
- Path: `slay-the-spider/solution/writeup.md`
- Commit: `cec10dbf504f0ec5d92672fb51f4dc1299cdca73`
- URL: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/slay-the-spider/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
