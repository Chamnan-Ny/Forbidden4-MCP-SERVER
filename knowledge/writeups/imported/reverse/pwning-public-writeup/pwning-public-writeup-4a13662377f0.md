# pwn350 omegago

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75755C5889B3360A`
> Repository: pwning/public-writeup
> Original path: hitcon2016/pwn350-omegago/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn350-omegago/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

Want to fight with AlphaGo? Beat OmegaGo first. nc {target_ip} 31337 Note: The game rule has been simplified to make life easier. (link to binary and libc)

## Concept

Want to fight with AlphaGo? Beat OmegaGo first. nc {target_ip} 31337 Note: The game rule has been simplified to make life easier. (link to binary and libc)

## Objective

Reproduce the documented solution for pwn350 omegago and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)
- Reversing (command 3)
- Exploit

## Tools

netcat

## Phases

### analysis: Reversing

Reversing the Go implementation, we see that it creates computer and human player objects that implement a virtual Play method. The computer's Play method implements the mirror go strategy and the human's Play method reads 10 bytes into a global buffer, g_input and interprets them as board coordinates or commands (regret, surrender). The program represents boards using a bitmap. Each position on the 19x19 board has three possible states, empty (. - 0), computer (O - 1), or human (X - 2). Each of

```cpp
class Player {
 public:
  virtual void Play(GameState *state, int player_number, uint32_t *row, uint32_t *col) {};
};

class Human : public Player { ... };
class Computer : public Player { ... };
```

**Expected:** we see that it creates computer and human player objects that implement a virtual Play method.

### analysis: Reversing (command 2)

Reversing the Go implementation, we see that it creates computer and human player objects that implement a virtual Play method. The computer's Play method implements the mirror go strategy and the human's Play method reads 10 bytes into a global buffer, g_input and interprets them as board coordinates or commands (regret, surrender). The program represents boards using a bitmap. Each position on the 19x19 board has three possible states, empty (. - 0), computer (O - 1), or human (X - 2). Each of

```cpp
struct GameState {
  uint64_t board_bitmap[12];
  uint32_t move_row;
  uint32_t move_row;
  uint32_t player;
  uint32_t pad0;
  double player1_time_remaining;
  double player2_time_remaining;
};
```

**Expected:** we see that it creates computer and human player objects that implement a virtual Play method.

### analysis: Reversing (command 3)

Reversing the Go implementation, we see that it creates computer and human player objects that implement a virtual Play method. The computer's Play method implements the mirror go strategy and the human's Play method reads 10 bytes into a global buffer, g_input and interprets them as board coordinates or commands (regret, surrender). The program represents boards using a bitmap. Each position on the 19x19 board has three possible states, empty (. - 0), computer (O - 1), or human (X - 2). Each of

```cpp
GameState *g_history[364];
GameState g_current_state;
```

**Expected:** we see that it creates computer and human player objects that implement a virtual Play method.

### exploitation: Exploit

In order to trigger teh bug, we need to construct a game which takes greater than 394 moves, taking into account that repeat positions are not allowed, and the board only has 19x19, or 361 points. To do this, we use the concept of ko. Here, we show a mirrored ko situation on a smaller board. By making a formation like the above, X (the human) can capture at C3. The computer will make the corresponding mirrored move at H3, leading to: Next, X moves elsewhere, say A1, and O mirrors accordingly: No

Documented artifact:
ABCDEFGHIJ
1 
2  XO    XO
3 XO O  X XO
4  XO    XO
5

**Expected:** show a mirrored ko situation on a smaller board.

### exploitation: Exploit (command 2)

In order to trigger teh bug, we need to construct a game which takes greater than 394 moves, taking into account that repeat positions are not allowed, and the board only has 19x19, or 361 points. To do this, we use the concept of ko. Here, we show a mirrored ko situation on a smaller board. By making a formation like the above, X (the human) can capture at C3. The computer will make the corresponding mirrored move at H3, leading to: Next, X moves elsewhere, say A1, and O mirrors accordingly: No

Documented artifact:
ABCDEFGHIJ
1 
2  XO    XO
3 X XO  XO O
4  XO    XO
5

**Expected:** show a mirrored ko situation on a smaller board.

### exploitation: Exploit (command 3)

In order to trigger teh bug, we need to construct a game which takes greater than 394 moves, taking into account that repeat positions are not allowed, and the board only has 19x19, or 361 points. To do this, we use the concept of ko. Here, we show a mirrored ko situation on a smaller board. By making a formation like the above, X (the human) can capture at C3. The computer will make the corresponding mirrored move at H3, leading to: Next, X moves elsewhere, say A1, and O mirrors accordingly: No

Documented artifact:
ABCDEFGHIJ
1 X
2  XO    XO
3 X XO  XO O
4  XO    XO
5          O

**Expected:** show a mirrored ko situation on a smaller board.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/pwn350-omegago/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn350-omegago/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
