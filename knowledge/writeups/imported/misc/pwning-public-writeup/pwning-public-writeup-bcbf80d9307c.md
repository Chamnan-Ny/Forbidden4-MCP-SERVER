# pwn140 cards

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71CB973B67FF9A26`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/pwn140-cards/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn140-cards/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

We're given the binary and the source code. The game starts by asking you to enter up to 52 cards, where cards are 64-bit nonzero integers. It then performs some unnecessary shuffling to the cards and starts the game. The game consists of many rounds of both you and the opponent choosing a card, and whoever chooses the larger card wins the round. The game continues until you have chosen every card exactly once. If you win more rounds than the opponent, you get the flag. However, the game appears to be impossible to win, since the opponent will always choose the card above yours in sorted order (modulo the number of cards). We'll either need to find a bug that allows us to win the game, or control RIP and point it to giveFlag. The binary has mostly all modern protections enabled.

## Concept

We're given the binary and the source code. The game starts by asking you to enter up to 52 cards, where cards are 64-bit nonzero integers. It then performs some unnecessary shuffling to the cards and starts the game. The game consists of many rounds of both you and the opponent choosing a card, and whoever chooses the larger card wins the round. The game continues until you have chosen every card exactly once. If you win more rounds than the opponent, you get the flag. However, the game appears to be impossible to win, since the opponent will always choose the card above yours in sorted order (modulo the number of cards). We'll either need to find a bug that allows us to win the game, or control RIP and point it to giveFlag. The binary has mostly all modern protections enabled.

## Objective

Reproduce the documented solution for pwn140 cards and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

After failing to find an off-by-one or an uninitialized value in the playGame function, I redirected my attention to the pointless shuffle function: Since val % size can be negative if val is negative, the code attempts to ensure that the value is always positive before doing the swap. However, there is exactly one negative number that remains negative after inverting its sign, namely 0x8000000000000000, since two's complement negation results in -val == (~val) + 1. Therefore, we can swap deck[v

```c
void shuffle(long long *deck, int size) {
  int i;
  for (i = 0; i < size; i++) {
    long long val = deck[i];
    if (val < 0ll) {
      val = -val;
    }

    long long temp = deck[val % size];
    deck[val % size] = deck[(i + 1) % size];
    deck[(i + 1) % size] = temp;
  }
}
```

**Expected:** we see that deck[-1] is the return address for shuffle.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/pwn140-cards/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn140-cards/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
