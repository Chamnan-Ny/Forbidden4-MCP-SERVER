# Crossroad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAAA1DA7E0E53642`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Reverse/Crossroad.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Crossroad.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

Let's reverse the binary with Ghidra. First I go to the entry function to know where the main is. The first argument is the main function, so I rename it. I also change the signature function for main. So there isn't much happening here in the main function: it checks if I have provided exactly one argument. If I have not, it does set the flag_valid global variable to 0xff, and otherwise copies my argument into the global variable input_str. So where is the flag check happening? As it needs to happen after main, it probably happens in the .fini section. In Ghidra, I indeed see the _FINI_0 to _FINI_4 functions. By opening the program with gdb, I see that the functions are visited in decreasing order.

## Concept

Reproduce the documented solution for Crossroad and recover the flag.

## Objective

Reproduce the documented solution for Crossroad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- _FINI_4
- _FINI_3
- _FINI_2
- Solution

## Tools

gdb, file, ghidra

## Phases

### analysis: _FINI_4

This function basically does nothing really interesting.

```c
void _FINI_4(void)

{
  if (DAT_00104200 != '\0') {
    return;
  }
  __cxa_finalize(PTR_LOOP_00104068);
  FUN_001010f0();
  DAT_00104200 = 1;
  return;
}
```

### analysis: _FINI_3

Recall that input_str is a global variable containing our input. So this function opens a file that was given as a parameter, and then reads its content. The file needs to be composed of 8 lines, each line ending by a single character (in practice, any character is authorized as end of line, even if it is not technically a line break). Then each line is composed of 0x18 characters that are digits between 0 and 3. Those digits are extracted and converted to their integer value into an 8*0x18 arra

```c
void _FINI_3(void)
{
  ssize_t sVar1;
  byte c;
  int file;
  int j;
  int i;
  
  if (input_valid != -1) {
    file = open(&input_str,0);
    if (file < 0) {
                    /* WARNING: Subroutine does not return */
      exit(1);
    }
    for (i = 0; i < 8; i = i + 1) {
      for (j = 0; j < 0x18; j = j + 1) {
        sVar1 = read(file,&c,1);
        if (((sVar1 != 1) || ((char)c < '0')) || ('3' < (char)c)) {
                    /* WARNING: Subroutine does not return */
          exit(1);
        }
        (&string_from_file)[j + i * 0x18] = c ^ 0x30;
      }
      sVar1 = read(file,&c,1);
      if (sVar1 != 1) {
                    /* WARNING: Subroutine does not return */
        exit(1);
      }
    }
    close(file);
  }
  return;
}
```

### analysis: _FINI_2

This function is a little bit more complex. This is where the first real checks occur. First the function initializes an array of size 49 filled with zeroes. Then there is a list of 0x24 rules (indexed by j). Each rule is defined using 3 values: local18 which is the byte at address 0x104080 + 4*j local19 which is the byte at address 0x104080 + 4*j + 1 local20 which is the byte at address 0x104080 + 4*j + 2 Basically, the rule checks if there are exactly local20 consecutive cells in column local1

```c
void _FINI_2(void)
{
  long i;
  undefined8 *local_array;
  undefined8 local_1a8 [49];
  byte local_19;
  uint local_18;
  uint done;
  int k;
  uint j;
  
  local_array = local_1a8;
  for (i = 0x30; i != 0; i = i + -1) {
    *local_array = 0;
    local_array = local_array + 1;
  }
  if (input_valid != -1) {
    for (j = 0; j > 6;
      done = 0;
      for (k = *(int *)((long)local_1a8 +
                       ((long)(int)(uint)((byte)(&DAT_00104081)[(long)(int)j * 4] >> 6) +
                       (long)(int)(uint)(*(ushort *)(&DAT_00104080 + (long)(int)j * 4) & 0x3fff) * 4
                       ) * 4); k < 8; k = k + 1) {
        if (local_19 == (&string_from_file)[(int)(local_18 + k * 0x18)]) {
          *(int *)((long)local_1a8 + ((long)(int)(uint)local_19 + (long)(int)local_18 * 4) * 4) =
               k + 1;
          done = done + 1;
        }
        else {
          if (0 < (int)done) break;
        }
      }
      if (done != (*(ushort *)(&DAT_00104082 + (long)(int)j * 4) & 0x3fff)) {
                    /* WARNING: Subroutine does not return */
        exit(1);
      }
    }
  }
  return;
}
```

### exploitation: Solution

I first thought at trying a program to solve it for me, but could not fine one which accepts different colors and an incomplete set of constraints. I could have programmed one myself, but it was much easier to just draw it and solve it myself. So I extracted with gdb the different values for the constraints, took a pen and paper to write them and solve it. Here you go for the manual solve (I converted color numbers to letters to avoid confusions): which gives me the correct file: I then just hav

**Expected:** 332223333223333223010011
332332332322332222101000
332332332333332332000001
332332332322332222011001
332332332332332222101011
332332332332332332010100
332332332332332332101010
332223333223332332111100

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Reverse/Crossroad.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Reverse/Crossroad.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
