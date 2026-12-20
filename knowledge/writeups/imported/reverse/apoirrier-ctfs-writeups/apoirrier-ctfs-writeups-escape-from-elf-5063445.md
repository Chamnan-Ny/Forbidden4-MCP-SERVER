# Escape from ELF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D111AE4D06C417A8`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Reverse/Escape.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Escape.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

Let's decompile the binary with Ghidra. As usual, I go to the entry function to know which is my main function (it is the first argument of libc_start_main). I rename it and give it its proper signature. From reading the main function, I understand that I need to enter 3 arguments. Each argument is actually a 64 bits integer encoded as hexadecimal, which is extracted thanks to the strtoull function. For each argument, I need to pass the challenge given by the check function and parametrized by data provided in PTR_DAT_00104400 (it is a list of 3 pointers pointing to actual challenge data described below).

## Concept

Reproduce the documented solution for Escape from ELF and recover the flag.

## Objective

Reproduce the documented solution for Escape from ELF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The Challenge
- The Challenge (command 2)
- Solution

## Tools

python, pwntools, ghidra

## Phases

### analysis: The Challenge

In this function, data1 and data2 are the given challenge parameters, and arg is the integer I gave as a parameter. What it does is the following. For i ranging from 7 to 0, it extracts its i-th byte, and separates the 4 highest from the 4 lowest bits. It is then passed to the check2 function. check2 first performs a conversion of the 4 highest bits of my argument byte. There are only 5 possibilities: if it is 8 then offset = -w where w = *(short*)(data2 + 6) if it is 2 then offset = w if it is

```c
int check(undefined8 data1,undefined8 data2,undefined8 arg)
{
  undefined8 arg_;
  undefined8 data2_;
  undefined8 data1_;
  uint local_18;
  byte local_14;
  int i;
  int ret;
  
  data1_ = data1;
  data2_ = data2;
  arg_ = arg;
  ret = 1;
  i = 7;
  while( true ) {
    if (i > 4);
    local_14 = *(byte *)((long)&arg_ + (long)i) & 0xf;
    ret = check2(data1_,data2_,&local_18);
    if (ret != 1) break;
    i = i + -1;
  }
  return ret;
}
```

### analysis: The Challenge (command 2)

In this function, data1 and data2 are the given challenge parameters, and arg is the integer I gave as a parameter. What it does is the following. For i ranging from 7 to 0, it extracts its i-th byte, and separates the 4 highest from the 4 lowest bits. It is then passed to the check2 function. check2 first performs a conversion of the 4 highest bits of my argument byte. There are only 5 possibilities: if it is 8 then offset = -w where w = *(short*)(data2 + 6) if it is 2 then offset = w if it is

```c
undefined4 check2(short *data1,undefined *data2,int *arg_byte)
{
  char cVar1;
  char cVar2;
  short next;
  size_t len;
  int i;
  short offset;
  
  offset = 0;
  if (*arg_byte == 8) {
    offset = -*(short *)(data2 + 6);
  }
  else {
    if (*arg_byte == 2) {
      offset = *(short *)(data2 + 6);
    }
    else {
      if (*arg_byte == 6) {
        offset = 1;
      }
      else {
        if (*arg_byte == 4) {
          offset = -1;
        }
      }
    }
  }
  i = 0;
  while( true ) {
    if ((int)(uint)*(byte *)(arg_byte + 1) <= i) {
      return 1;
    }
    next = offset + *data1;
    cVar1 = data2[(long)(int)next + 8];
    len = strlen(data2 + 8);
    if ((len <= (ulong)(long)next) || (next < 0)) {
      *data1 = *(short *)(data2 + 2);
      return 0xffffffff;
    }
    cVar2 = xor(*data2,0x38);
    if (cVar1 == cVar2) {
      return 0xffffffff;
    }
    if (cVar1 == data2[4]) break;
    *data1 = next;
    i = i + 1;
  }
  *data1 = next;
  return 0;
}
```

### exploitation: Solution

I guess I could have solved the three mazes with a program, but as they are small and there are only 3 I solved them by hand. To do so, I have created the following program to extract a maze and print it: For example the first maze, starting point is S and exit is T: Flag:

```python
from pwn import *

MAZES_ADDR = [0x4050, 0x4118, 0x4268]

def print_maze(m):
    elf = ELF("./dghack2021-escape", False)
    maze = MAZES_ADDR[m]
    size = elf.read(maze + 6, 1)[0]
    start = elf.read(maze + 2, 1)[0]
    win = elf.read(maze + 4, 1)
    lose = bytes([elf.read(maze, 1)[0] ^ 0x38])
    labyrinthe = elf.string(maze+8)
    labyrinthe = labyrinthe.replace(lose, b"O").replace(win, b"T").replace(bytes([labyrinthe[start]]), b".").decode()
    labyrinthe = labyrinthe[:start] + "S" + labyrinthe[start+1:]

    for i in range(len(labyrinthe) // size):
        for j in range(size):
            print(labyrinthe[i*size+j], end="")
        print()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Reverse/Escape.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Escape.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
