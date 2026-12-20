# Optimus Prime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-135443D8FE6B91AE`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Reverse/Optimus_Prime/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/Optimus_Prime/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

You must protect the planet. If the Decepticons find the password before us, then our people are truly finished. Format : <REDACTED_FLAG> Author : SoEasY

## Concept

You must protect the planet. If the Decepticons find the password before us, then our people are truly finished. Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Optimus Prime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

python, pwntools, file

## Phases

### analysis: Write Up

First of all, let's check the binary we've got. To be fast, this challenge was pretty straightforward (especially because the functions symbols were provided). It's a Takuzu game with a given grid of 16x16 bytes (see init_grid()). The Takuzu is a sort of binary Sudoku with xx constraints that need to be met: equal number of 1s and 0s in each row and column no more than two of either number adjacent to each other there can be no identical rows or columns Dumping the grid after init, we've got thi

```bash
file optimus_prime
optimus_prime: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=32b8f8bb119f4490a1c40ed74d8b3bb71d388e14, for GNU/Linux 3.2.0, not stripped

./optimus_prime
Autobots, transform and roll out! Bumblebee, give me the password: <REDACTED_SECRET>
Autobots, fall back! Get to the tower!
```

### analysis: Write Up (command 2)

First of all, let's check the binary we've got. To be fast, this challenge was pretty straightforward (especially because the functions symbols were provided). It's a Takuzu game with a given grid of 16x16 bytes (see init_grid()). The Takuzu is a sort of binary Sudoku with xx constraints that need to be met: equal number of 1s and 0s in each row and column no more than two of either number adjacent to each other there can be no identical rows or columns Dumping the grid after init, we've got thi

```c
void __fastcall parse_buffer_to_grid(unsigned __int8 *INPUT)
{
  _BYTE *_GRID; // rax
  int i; // edx

  _GRID = &GRID;

  for ( i = 15; i != 271; i += 16 )
  {
    if ( *_GRID == 0xFF )
      *_GRID = (int)INPUT[(i - 15) >> 3] >> 7;
    if ( _GRID[1] == 0xFF )
      _GRID[1] = ((int)INPUT[(i - 14) >> 3] >> 6) & 1;
    if ( _GRID[2] == 0xFF )
      _GRID[2] = ((int)INPUT[(i - 13) >> 3] >> 5) & 1;
    if ( _GRID[3] == 0xFF )
      _GRID[3] = ((int)INPUT[(i - 12) >> 3] >> 4) & 1;
    if ( _GRID[4] == 0xFF )
      _GRID[4] = ((int)INPUT[(i - 11) >> 3] >> 3) & 1;
    if ( _GRID[5] == 0xFF )
      _GRID[5] = ((int)INPUT[(i - 10) >> 3] >> 2) & 1;
    if ( _GRID[6] == 0xFF )
      _GRID[6] = ((int)INPUT[(i - 9) >> 3] >> 1) & 1;
    if ( _GRID[7] == 0xFF )
      _GRID[7] = INPUT[(i - 8) >> 3] & 1;
    if ( _GRID[8] == 0xFF )
      _GRID[8] = (int)INPUT[(i - 7) >> 3] >> 7;
    if ( _GRID[9] == 0xFF )
      _GRID[9] = ((int)INPUT[(i - 6) >> 3] >> 6) & 1;
    if ( _GRID[10] == 0xFF )
      _GRID[10] = ((int)INPUT[(i - 5) >> 3] >> 5) & 1;
    if ( _GRID[11] == 0xFF )
      _GRID[11] = ((int)INPUT[(i - 4) >> 3] >> 4) & 1;
    if ( _GRID[12] == 0xFF )
      _GRID[12] = ((int)INPUT[(i - 3) >> 3] >> 3) & 1;
    if ( _GRID[13] == 0xFF )
      _GRID[13] = ((int)INPUT[(i - 2) >> 3] >> 2) & 1;
    if ( _GRID[14] == 0xFF )
      _GRID[14] = ((int)INPUT[(i - 1) >> 3] >> 1) & 1;
    if ( _GRID[15] == 0xFF )
      _GRID[15] = INPUT[i >> 3] & 1;
    _GRID += 16;
  }
}
```

### analysis: Write Up (command 3)

First of all, let's check the binary we've got. To be fast, this challenge was pretty straightforward (especially because the functions symbols were provided). It's a Takuzu game with a given grid of 16x16 bytes (see init_grid()). The Takuzu is a sort of binary Sudoku with xx constraints that need to be met: equal number of 1s and 0s in each row and column no more than two of either number adjacent to each other there can be no identical rows or columns Dumping the grid after init, we've got thi

```py
from pwn import *

r = process("./optimus_prime")

solution = [
    0b01100110, 0b01001011,
    0b10011011, 0b01001001,
    0b11010100, 0b10110100,
    0b00100110, 0b11001011,
    0b11011001, 0b01001001,
    0b11011001, 0b00110100,
    0b00100110, 0b10110110,
    0b10010011, 0b01001011,
    0b11001001, 0b10011001,
    0b01100100, 0b10110110,
    0b00110110, 0b01101010,
    0b10011001, 0b10010101,
    0b01101010, 0b01100110,
    0b10010100, 0b10011011,
    0b00101101, 0b10110100,
    0b01101011, 0b01100100
]

solution_string = b''

for byte in solution:
    solution_string += byte.to_bytes(1, 'big')

log.warn(f"Testing solution: {solution_string}")

r.sendline(solution_string)
print(r.recvall().decode(), end="")
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Reverse/Optimus_Prime/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/Optimus_Prime/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
