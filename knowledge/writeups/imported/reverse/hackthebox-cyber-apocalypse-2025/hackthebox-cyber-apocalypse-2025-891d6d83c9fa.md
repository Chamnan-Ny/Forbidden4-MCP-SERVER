# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7512E07A7EEED388`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: reversing/[Easy] Impossimaze/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Easy]%20Impossimaze/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Impossimaze 12th February 2025 / Document No. D25.102.26 Prepared By: clubby789 Challenge Author: clubby789 Difficulty: Easy

## Concept

The binary is stripped, but luckily is small. We'll identify and navigate to main - We begin by loading the dimensions of the terminal, and initialising x and y to the midpoint. keycode is initialised to 0, but we'll see later is loaded from getch at the end of each loop. These keycodes correspond to left, right, down, up and modify the x and y position. To reach this code, we'll resize our terminal to 13x37, using the dimension counter to guide us. Once we resize it correctly, the flag appears and begins flashing.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Using a decompiler

## Phases

### analysis: Analysis

The binary is stripped, but luckily is small. We'll identify and navigate to main - We begin by loading the dimensions of the terminal, and initialising x and y to the midpoint. keycode is initialised to 0, but we'll see later is loaded from getch at the end of each loop. These keycodes correspond to left, right, down, up and modify the x and y position. To reach this code, we'll resize our terminal to 13x37, using the dimension counter to guide us. Once we resize it correctly, the flag appears

```c
int32_t main(int32_t argc, char** argv, char** envp)

  void* fsbase
  int64_t rax = *(fsbase + 0x28)
  initscr()
  cbreak()
  noecho()
  curs_set(0)
  keypad(stdscr, 1)
  int32_t init_height = getmaxy(stdscr)
  int32_t init_width = getmaxx(stdscr)
  int32_t x = ((init_width u>> 0x1f) + init_width) s>> 1
  int32_t y = ((init_height u>> 0x1f) + init_height) s>> 1
  int32_t keycode = 0
  void var_58
  void* s = &var_58
  int32_t i
  
  do
      int32_t height = getmaxy(stdscr)
      int32_t width = getmaxx(stdscr).d
      
      if (keycode == 0x104)
          x -= x s> 1
      else if (keycode s> 0x104)
          x += keycode == 0x105
      else if (keycode == 0x102)
          y += 1
      else if (keycode == 0x103)
          y -= y s> 1
```

### analysis: Analysis (command 2)

The binary is stripped, but luckily is small. We'll identify and navigate to main - We begin by loading the dimensions of the terminal, and initialising x and y to the midpoint. keycode is initialised to 0, but we'll see later is loaded from getch at the end of each loop. These keycodes correspond to left, right, down, up and modify the x and y position. To reach this code, we'll resize our terminal to 13x37, using the dimension counter to guide us. Once we resize it correctly, the flag appears

```c
werase(stdscr)
wattr_on(stdscr, 0x100000, 0)
wborder(stdscr, 0, 0, 0, 0, 0, 0, 0, 0)
if (width s> 2)
    int32_t _x = 1
    
    do
        int32_t _y = 1
        
        if (height s> 2)
            do
                int32_t rax_14 = get_value(_x, _y)
                
                if (rax_14 s> 0x3c)
                    keycode = (sbb.d(keycode, keycode, rax_14 - 0x3d u< 0x78) & 0xffffffca) + 0x56
                else
                    keycode = 0x41
                    
                    if (rax_14 s<= 0x1e)
                        keycode = (sbb.d(0x41, 0x41, rax_14 u< 0x1f) & 0xffffff85) + 0x56
                
                if (wmove(stdscr, zx.q(_y), zx.q(_x)) != 0xffffffff)
                    waddch(stdscr, zx.q(sx.d(keycode.b)))
                
                _y += 1
            while (_y != height - 1)
        
        _x += 1
    while (width - 1 != _x)
```

### analysis: Analysis (command 3)

The binary is stripped, but luckily is small. We'll identify and navigate to main - We begin by loading the dimensions of the terminal, and initialising x and y to the midpoint. keycode is initialised to 0, but we'll see later is loaded from getch at the end of each loop. These keycodes correspond to left, right, down, up and modify the x and y position. To reach this code, we'll resize our terminal to 13x37, using the dimension counter to guide us. Once we resize it correctly, the flag appears

```c
if (wmove(stdscr, zx.q(y), zx.q(x)) != 0xffffffff)
        waddch(stdscr, 'X')
    
    wattr_off(stdscr, 0x200000, 0)
    snprintf(s: bufptr, maxlen: 0x10, format: "%d:%d", zx.q(height), zx.q(width))
    
    if (wmove(stdscr, 0, 0) != 0xffffffff)
        waddnstr(stdscr, bufptr, 0xffffffff)
    
    if (height == 13 && width == 37)
        wattr_on(stdscr, 0x80000, 0)
        wattr_on(stdscr, 0x200000, 0)
        void* rbp_1 = &data_40c0
        
        for (int32_t j = 6; j != 0x1e; )
            uint64_t j_1 = zx.q(j)
            j += 1
            
            if (wmove(stdscr, 6, j_1) != 0xffffffff)
                waddch(stdscr, zx.q(*(&data_4120 + sx.q(*rbp_1))))
            
            rbp_1 += 4
        
        wattr_off(stdscr, 0x200000, 0)
        wattr_off(stdscr, 0x80000, 0)
    
    keycode_ = wgetch(stdscr)
    keycode = keycode_
while (keycode_ != 'q')
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `reversing/[Easy] Impossimaze/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/reversing/[Easy]%20Impossimaze/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
