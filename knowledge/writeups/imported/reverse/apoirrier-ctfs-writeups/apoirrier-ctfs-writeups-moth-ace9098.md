# Moth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7373C4315C5EC845`
> Repository: apoirrier/CTFs-writeups
> Original path: ECW2023/Reverse/Moth.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/ECW2023/Reverse/Moth.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** ECW 2023
**Difficulty:** 

## Description

Let's reverse this program using Ghidra. I find the address of the main function as the first argument of libc_start_main in the entry function. Here is the decompiled code: The input is provided as first argument on the command line, should be 0x51 bytes long, and FUN_001011cd(input) should be non zero. With this easy program, it should be able to use static analysis to get constraints, using angr for example, but for some reason I didn't manage to make it work. Thus, I reversed the function by hand.

## Concept

Reproduce the documented solution for Moth and recover the flag.

## Objective

Reproduce the documented solution for Moth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Reversing the function
- First test
- Finding a solution

## Tools

python, ghidra

## Phases

### analysis: Reversing the function

Let's understand what the FUN_001011cd function does. The following extract is the reversed code from Ghidra with some variables renamed for clarity. To get the flag, the function needs to return 0. We can see that there is a main double loop (with variables i and j, which retrieve the character j+i*9 from the input string). This current_char then undergoes four tests: first, a test which checks if it is a character between 'a' and 'e', and if it is not, it fails the function; second, a test inv

```c
bool FUN_001011cd(long param_1)

{
  char cVar1;
  int iVar2;
  uint current_ret;
  int i;
  int j;
  int x;
  int y;
  int delta_i;
  int delta_j;
  int ret;
  int k;
  char current_char;
  
  current_ret = 0;
  i = 0;
  do {
    if (8 > ((byte)k & 0x1f) & 1U);
      }
      return ret == 0;
    }
    for (j = 0; j < 9; j = j + 1) {
      current_char = *(char *)(param_1 + (j + i * 9));
      if ((current_char < 'a') || ('e' < current_char)) {
        return false;
      }
      cVar1 = (&DAT_00102020)[j + i * 9];
      iVar2 = FUN_00101169((int)cVar1);
      if (iVar2 < current_char + -0x60) {
        current_ret = current_ret | 1;
      }
      for (x = 0; x < 9; x = x + 1) {
        for (y = 0; y < 9; y = y + 1) {
          if ((((y != j) || (x != i)) && (cVar1 == (&DAT_00102020)[y + x * 9])) &&
             (current_char == *(char *)(param_1 + (y + x * 9)))) {
            current_ret = current_ret | 2;
          }
        }
      }
      for (delta_i = -1; delta_i < 2; delta_i = delta_i + 1) {
        for (delta_j = -1; delta_j < 2; delta_j = delta_j + 1) {
          if (((((-1 < delta_j + j) && (-1 < delta_i + i)) &&
               ((delta_j + j < 9 && (delta_i + i < 9)))) && ((delta_j != 0 || (delta_i != 0)))) &&
             (current_char == *(char *)(param_1 + (delta_j + j + (i + delta_i) * 9)))) {
            current_ret = current_ret | 4;
          }
        }
      }
    }
    i = i + 1;
  } while( true );
}
```

**Expected:** return 0.

**Fallback:** if it is a character between 'a' and 'e', and if it is not, it fails the function; second, a test involving the constant (&DAT_00102020)[j + i * 9] and FUN_00101169; a third test with loops on x and y; and a last test with loops delta_x and delta_y.

### analysis: First test

FUN_00101169 is the following function: Given its input parameter param_1, it returns the number of times DAT_00102020[i,j] is equal to param_1. If there are z such numbers, then our input character should not be greater than 'a' + z.

```c
int FUN_00101169(char param_1)
{
  int ret;
  int i;
  int j;
  
  ret = 0;
  for (i = 0; i < 9; i = i + 1) {
    for (j = 0; j < 9; j = j + 1) {
      if (param_1 == (&DAT_00102020)[j + i * 9]) {
        ret = ret + 1;
      }
    }
  }
  return ret;
}
```

**Expected:** returns the number of times DAT_00102020[i,j] is equal to param_1.

### exploitation: Finding a solution

I used claripy to recreate the problem and add the constraints. Here is the complete Python code: Solution: bcaedbabaadbcacdcdbcadbebabdebecaceccadadedabdbebcbcedcacaedababebdbcedcacacedaba Flag:

```python
import claripy

data = [ 0x01, 0x01, 0x01, 0x01, 0x02, 0x03, 0x03, 0x04, 0x05, 0x06, 0x01, 0x07, 0x02, 0x02, 0x03, 0x04, 0x04, 0x05, 0x06, 0x07, 0x07, 0x07, 0x02, 0x02, 0x08, 0x04, 0x05, 0x06, 0x07, 0x09, 0x09, 0x09, 0x09, 0x08, 0x04, 0x05, 0x06, 0x0a, 0x09, 0x0b, 0x0b, 0x08, 0x08, 0x08, 0x0d, 0x0a, 0x0a, 0x0a, 0x0c, 0x0b, 0x0b, 0x0e, 0x0d, 0x0d, 0x0a, 0x0f, 0x0f, 0x0c, 0x0b, 0x0e, 0x0e, 0x0e, 0x0d, 0x10, 0x0f, 0x0f, 0x0f, 0x12, 0x13, 0x13, 0x13, 0x0d, 0x10, 0x10, 0x11, 0x12, 0x12, 0x12, 0x12, 0x13, 0x13, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00 ][:0x51]

def FUN_00101169(x):
    res = 0
    for i in range(9):
        for j in range(9):
            if x == data[i+j*9]:
                res += 1
    return res

variables = [claripy.BVS(f'var{i}', 8) for i in range(0x51)]
s = claripy.Solver()

for i,x in enumerate(variables):
    s.add(x >= claripy.BVV(1, 8))
    s.add(x = 0 and i+x = 0 and j+y < 9:
                    s.add(variables[i*9+j] != variables[(i+x)*9+j+y])

print(s.satisfiable())
flag = ""
for x in variables:
    flag += chr(0x60+s.eval(x, 1)[0])
print(flag)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `ECW2023/Reverse/Moth.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/ECW2023/Reverse/Moth.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
