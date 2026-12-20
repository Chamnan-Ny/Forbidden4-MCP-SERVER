# Wargames (Blox 1 & 2)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C60A0C8E502E8D7`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/csaw-quals-2020/blox/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/blox/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

There is a tetris game and you need to draw RET2 using the blocks. I don't really feel like explaining the code but basically I just converted the check function to z3 code (see z3sice.py). Read the code yourself, there's comments

## Concept

There is a tetris game and you need to draw RET2 using the blocks. I don't really feel like explaining the code but basically I just converted the check function to z3 code (see z3sice.py). Read the code yourself, there's comments

## Objective

Reproduce the documented solution for Wargames (Blox 1 & 2) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1
- Part 1 (command 2)

## Tools

z3

## Phases

### analysis: Part 1

There is a tetris game and you need to draw RET2 using the blocks. I don't really feel like explaining the code but basically I just converted the check function to z3 code (see z3sice.py). Read the code yourself, there's comments

Documented artifact:
## #########
# ##   #   #
## ##  # ###
# ##   # #  
# #### # ###

### analysis: Part 1 (command 2)

There is a tetris game and you need to draw RET2 using the blocks. I don't really feel like explaining the code but basically I just converted the check function to z3 code (see z3sice.py). Read the code yourself, there's comments

```c
__int64 check_cheat_codes()
{
  unsigned int groupnum; // [rsp+Ch] [rbp-4h]

  for ( groupnum = 0; groupnum <= 3; ++groupnum )// FOR_EACH_BLK
  {
    if ( !(unsigned int)check_cheatcodes_y(groupnum) || !(unsigned int)check_cheatcodes_x(groupnum) )
      return 0LL;
  }
  return 1LL;
}
__int64 __fastcall check_cheatcodes_x(int i)
{
  unsigned int y; // [rsp+8h] [rbp-Ch]
  char num_minos; // [rsp+Eh] [rbp-6h]
  char xor_sum; // [rsp+Fh] [rbp-5h]
  unsigned int x; // [rsp+10h] [rbp-4h]

  for ( x = 0; x <= 2; ++x )                    // Iterate thru cols in 4 groups of 3
  {
    xor_sum = 0;
    num_minos = 0;
    for ( y = 0; y <= 4; ++y )                  // Iterate thru 5 rows
    {
      if ( board[NCOLS * (unsigned __int64)(y + 15) + 3 * i + x] )
      {
        xor_sum ^= y + 1;
        ++num_minos;
      }
    }
    if ( xor_sum != cheatcode_xorsum_x[3 * i + x] || num_minos != cheatcode_numminos_x[3 * i + x] )
      return 0LL;
  }
  return 1LL;
}
__int64 __fastcall check_cheatcodes_y(int i)
{
  unsigned int x; // [rsp+8h] [rbp-Ch]
  char num_minos; // [rsp+Eh] [rbp-6h]
  char xor_sum; // [rsp+Fh] [rbp-5h]
  unsigned int y; // [rsp+10h] [rbp-4h]

  for ( y = 0; y <= 4; ++y )                    // Iterate thru 5 rows
  {
    xor_sum = 0;
    num_minos = 0;
    for ( x = 0; x <= 2; ++x )                  // Iterate thru cols in 4 groups of 3
    {
      if ( board[NCOLS * (unsigned __int64)(y + 15) + 3 * i + x] )// horizontal sum of this group of 3
      {
        xor_sum ^= x + 1;
        ++num_minos;
      }
    }
    if ( xor_sum != cheatcode_xorsum_y[5 * i + y] || num_minos != cheatcode_numminos_y[5 * i + y] )// check col-wise sum for all 5 rows for this group
      return 0LL;
  }
  return 1LL;
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/csaw-quals-2020/blox/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/blox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
