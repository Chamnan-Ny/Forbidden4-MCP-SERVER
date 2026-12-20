# Strange Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44741E44CD341E0A`
> Repository: Dvd848/CTFs
> Original path: 2021_CheckPoint_CSA/Strange_Game.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Strange_Game.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 CheckPoint CSA
**Difficulty:** 

## Description

It's just winning a simple game. What could go wrong?

## Concept

It's just winning a simple game. What could go wrong?

## Objective

Reproduce the documented solution for Strange Game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools, file

## Phases

### exploitation: Solution

Let's connect to the attached service: Sounds simple enough. Let's try to play: Well, the computer seems pretty good at this. Doesn't seem very fair though, it can efficiently review all current and future moves to choose the optimal one. We should do the same. We'll start by implementing a basic representation of the game, in a file called number_scrabble.py (since from a quick search, that's what the game is called). This implementation uses bitmasks under the hood to represent the game state.

```bash
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Strange_Game]
└─$ nc strange-game.csa-challenge.com 4444

==================
   Strange Game
==================

• We take turns picking numbers from 1 to 9.
• The same number can't be chosen twice.
• First player to hold 3 numbers which, when added, make 15, wins.
• If all numbers are exhausted without a winner, the game is a tie.
• We will play 15 rounds of this game, alternating who goes first.
• Win or tie all 15 rounds and I'll give you the flag.

Press any key...
```

**Expected:** >>> WINNING_STATES_BITMASK = [OR_BITS(t) for t in combinations(VALID_MOVES, TUPLE_LENGTH) if sum(t) == TARGET_SCORE]
>>> [bin(x) for x in WINNING_STATES_BITMASK]
['0b1000100010', '0b101000010', '0b1000010100', '0b100100100', '0b11000100', '0b100011000', '0b10101000', '0b1110000']
>>> [GET_BITS_SET(x) for x in WINNING_STATES_BITMASK]
[[1, 5, 9], [1, 6, 8], [2, 4, 9], [2, 5, 8], [2, 6, 7], [3, 4, 8], [3, 5, 7], [4, 5, 6]]
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Strange_Game]
└─$ python3 solve.py
[+] Opening connection to strange-game.csa-challenge.com on port 4444: Done
[*] New game (round #1), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 3 6 7 8 9
        Player Two: 1 2 4 5
    Game tied

[*] New game (round #2), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9 5 6
    Game tied

[*] New game (round #3), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 5 6 7 8 9
        Player Two: 1 2 3 4
    Game tied

[*] New game (round #4), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9

### exploitation: Solution (command 2)

Let's connect to the attached service: Sounds simple enough. Let's try to play: Well, the computer seems pretty good at this. Doesn't seem very fair though, it can efficiently review all current and future moves to choose the optimal one. We should do the same. We'll start by implementing a basic representation of the game, in a file called number_scrabble.py (since from a quick search, that's what the game is called). This implementation uses bitmasks under the hood to represent the game state.

Documented artifact:
Round 1!
==================================================
New game
I'll go first.
==================================================
Available moves: 1 2 3 4 5 6 7 8 9
Past moves:
        Player One: None
        Player Two: None
Game still in progress
I choose to play 4.
==================================================
==================================================
Available moves: 1 2 3 5 6 7 8 9
Past moves:
        Player One: 4
        Player Two: None
Game still in progress
Choose your move: 6
==================================================
==================================================
Available moves: 1 2 3 5 7 8 9
Past moves:
        Player One: 4
        Player Two: 6
Game still in progress
I choose to play 8.
==================================================
==================================================
Available moves: 1 2 3 5 7 9
Past moves:
        Player One: 8 4
        Player Two: 6
Game still in progress
Choose your move: 3
=

**Expected:** >>> WINNING_STATES_BITMASK = [OR_BITS(t) for t in combinations(VALID_MOVES, TUPLE_LENGTH) if sum(t) == TARGET_SCORE]
>>> [bin(x) for x in WINNING_STATES_BITMASK]
['0b1000100010', '0b101000010', '0b1000010100', '0b100100100', '0b11000100', '0b100011000', '0b10101000', '0b1110000']
>>> [GET_BITS_SET(x) for x in WINNING_STATES_BITMASK]
[[1, 5, 9], [1, 6, 8], [2, 4, 9], [2, 5, 8], [2, 6, 7], [3, 4, 8], [3, 5, 7], [4, 5, 6]]
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Strange_Game]
└─$ python3 solve.py
[+] Opening connection to strange-game.csa-challenge.com on port 4444: Done
[*] New game (round #1), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 3 6 7 8 9
        Player Two: 1 2 4 5
    Game tied

[*] New game (round #2), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9 5 6
    Game tied

[*] New game (round #3), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 5 6 7 8 9
        Player Two: 1 2 3 4
    Game tied

[*] New game (round #4), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9

### exploitation: Solution (command 3)

Let's connect to the attached service: Sounds simple enough. Let's try to play: Well, the computer seems pretty good at this. Doesn't seem very fair though, it can efficiently review all current and future moves to choose the optimal one. We should do the same. We'll start by implementing a basic representation of the game, in a file called number_scrabble.py (since from a quick search, that's what the game is called). This implementation uses bitmasks under the hood to represent the game state.

```python
__all__ = ['NumberScrabble', 'Players']

from enum import Enum
from math import inf
from collections import namedtuple
from itertools import combinations
from functools import reduce
from typing import List, Tuple
import operator

TARGET_SCORE = 15
VALID_MOVES = range(1, 10)
TUPLE_LENGTH = 3

OR_BITS         = lambda bit_nums: reduce(operator.or_, (1  None:
        if not IS_BIT_SET(self._available_moves, move):
            raise ValueError(f"Move {move} not available")
        self.moves[player] = SET_BIT(self.moves[player], move)

    def undo_move(self, player: Players, move: int) -> None:
        if not IS_BIT_SET(self.moves[player], move):
            raise ValueError(f"Move {move} never performed by player {player}")
        self.moves[player] = UNSET_BIT(self.moves[player], move)

    @property
    def _available_moves(self) -> int:
        return (~(self.moves[Players.MY_PLAYER] | self.moves[Players.OTHER_PLAYER])) & ALL_MOVES_BITMASK

    @property
    def available_moves(self) -> List[int]:
        return GET_BITS_SET(self._available_moves)

    def __str__(self) -> str:
        return f"NumberScrabble(My moves = {GET_BITS_SET(self.moves[Players.MY_PLAYER])}, " \
               f"Other moves = {GET_BITS_SET(self.moves[Players.OTHER_PLAYER])}, " \
               f"Available moves: {GET_BITS_SET(self._available_moves)})"

    def __repr__(self) -> str:
        return str(self)

    def player_wins(self, player: Players) -> bool:
        return any( ((self.moves[player] & winning_state) == winning_state) for winning_state in WINNING_STATES_BITMASK)

    def game_over(self) -> bool:
        return any(self.player_wins(player) for player in Players) or self._available_moves == 0

    def get_best_move(self) -> int:
        # TODO: Implement
```

**Expected:** >>> WINNING_STATES_BITMASK = [OR_BITS(t) for t in combinations(VALID_MOVES, TUPLE_LENGTH) if sum(t) == TARGET_SCORE]
>>> [bin(x) for x in WINNING_STATES_BITMASK]
['0b1000100010', '0b101000010', '0b1000010100', '0b100100100', '0b11000100', '0b100011000', '0b10101000', '0b1110000']
>>> [GET_BITS_SET(x) for x in WINNING_STATES_BITMASK]
[[1, 5, 9], [1, 6, 8], [2, 4, 9], [2, 5, 8], [2, 6, 7], [3, 4, 8], [3, 5, 7], [4, 5, 6]]
...
┌──(user@kali)-[/media/sf_CTFs/checkpoint/Strange_Game]
└─$ python3 solve.py
[+] Opening connection to strange-game.csa-challenge.com on port 4444: Done
[*] New game (round #1), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 3 6 7 8 9
        Player Two: 1 2 4 5
    Game tied

[*] New game (round #2), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9 5 6
    Game tied

[*] New game (round #3), first player: OTHER_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 5 6 7 8 9
        Player Two: 1 2 3 4
    Game tied

[*] New game (round #4), first player: MY_PLAYER
[+] Playing...: Done
[*] Game over:
        Player One: 1 2 3 4 7
        Player Two: 8 9

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_CheckPoint_CSA/Strange_Game.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_CheckPoint_CSA/Strange_Game.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
