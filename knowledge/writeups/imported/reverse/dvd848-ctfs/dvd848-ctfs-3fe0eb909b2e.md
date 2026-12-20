# Sliding 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD26CF6AB490FB90`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion/Sliding_2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Sliding_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2021 Technion
**Difficulty:** 

## Description

This challenge is so easy my cousin can solve it in a few seconds! A binary file was attached.

## Concept

This challenge is so easy my cousin can solve it in a few seconds! A binary file was attached.

## Objective

Reproduce the documented solution for Sliding 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file, ghidra, radare2

## Phases

### exploitation: Solution

Let's run the binary file: So we need to provide a key. Let's open the executable with Ghidra and check the decompilation output. This is the main function: We can see that it reads an input of up to 300 characters. For each character, it calls char_to_int_05: This function reveals that the expected input is composed of digits 0-5. It simply converts the ASCII digits to integers. After the conversion, each integer is handled using some complex logic: Finally, the computed output is verified: So

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Sliding_2]
└─$ ./sliding_2
Enter key: test
Invalid Key
```

**Expected:** >>> [k + j *3 for j in range(3) for k in range(3)]
[0, 1, 2, 3, 4, 5, 6, 7, 8]
...
50
40 10 30 20
   60
...
import kociemba
import itertools

# kociemba accepts the input in the order of {U, R, F, D, L, B}

faces = [
            [0x03, 0x05, 0x02,   0x06, 0x01, 0x06,   0x04, 0x01, 0x06], # 5 | 50 | U
            [0x04, 0x04, 0x01,   0x03, 0x05, 0x05,   0x05, 0x06, 0x06], # 3 | 30 | R
            [0x06, 0x02, 0x02,   0x04, 0x03, 0x02,   0x05, 0x04, 0x04], # 1 | 10 | F
            [0x03, 0x02, 0x01,   0x05, 0x06, 0x03,   0x02, 0x05, 0x05], # 6 | 60 | D
            [0x02, 0x02, 0x05,   0x01, 0x02, 0x01,   0x06, 0x01, 0x01], # 4 | 40 | L
            [0x04, 0x06, 0x01,   0x04, 0x04, 0x03,   0x03, 0x03, 0x03], # 2 | 20 | B
        ]
          
color_id_to_encoding = {
    1: 'U',
    2: 'L',
    3: 'F',
    4: 'B',
    5: 'R',
    6: 'D'
}

"""
Move mapping
0 -> U
1 -> D'
2 -> L
3 -> R'
4 -> B
5 -> F'
"""
moves = {
    "R" : "333", 
    "R'": "3",
    "U" : "0", 
    "U'": "000", 
    "D" : "111", 
    "D'": "1", 
    "L" : "2", 
    "L'": "222", 
    "B" : "4", 
    "B'": "444", 
    "F" : "555",
...
┌──(user@kali)-[/media/sf_CTFs/technion/Sliding_2]
└─$ python3 solve.py
FRLDUDBUDBBUFRR

### exploitation: Solution (command 2)

Let's run the binary file: So we need to provide a key. Let's open the executable with Ghidra and check the decompilation output. This is the main function: We can see that it reads an input of up to 300 characters. For each character, it calls char_to_int_05: This function reveals that the expected input is composed of digits 0-5. It simply converts the ASCII digits to integers. After the conversion, each integer is handled using some complex logic: Finally, the computed output is verified: So

```c
undefined8 main(void)
{
  uint int_input;
  size_t input_len;
  undefined8 ret;
  long in_FS_OFFSET;
  int i;
  char user_input [312];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  printf("Enter key: ");
  __isoc99_scanf("%300s",user_input);
  input_len = strnlen(user_input,300);
  i = 0;
  do {
    if ((int)input_len <= i) {
      check_input();
      ret = 0;
LAB_5555555559a7:
      if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
        __stack_chk_fail();
      }
      return ret;
    }
    int_input = char_to_int_05(user_input[i]);
    if ((int)int_input < 0) {
      printf("Invalid Key");
      ret = 1;
      goto LAB_5555555559a7;
    }
    handle_input(int_input);
    i = i + 1;
  } while( true );
}
```

**Expected:** >>> [k + j *3 for j in range(3) for k in range(3)]
[0, 1, 2, 3, 4, 5, 6, 7, 8]
...
50
40 10 30 20
   60
...
import kociemba
import itertools

# kociemba accepts the input in the order of {U, R, F, D, L, B}

faces = [
            [0x03, 0x05, 0x02,   0x06, 0x01, 0x06,   0x04, 0x01, 0x06], # 5 | 50 | U
            [0x04, 0x04, 0x01,   0x03, 0x05, 0x05,   0x05, 0x06, 0x06], # 3 | 30 | R
            [0x06, 0x02, 0x02,   0x04, 0x03, 0x02,   0x05, 0x04, 0x04], # 1 | 10 | F
            [0x03, 0x02, 0x01,   0x05, 0x06, 0x03,   0x02, 0x05, 0x05], # 6 | 60 | D
            [0x02, 0x02, 0x05,   0x01, 0x02, 0x01,   0x06, 0x01, 0x01], # 4 | 40 | L
            [0x04, 0x06, 0x01,   0x04, 0x04, 0x03,   0x03, 0x03, 0x03], # 2 | 20 | B
        ]
          
color_id_to_encoding = {
    1: 'U',
    2: 'L',
    3: 'F',
    4: 'B',
    5: 'R',
    6: 'D'
}

"""
Move mapping
0 -> U
1 -> D'
2 -> L
3 -> R'
4 -> B
5 -> F'
"""
moves = {
    "R" : "333", 
    "R'": "3",
    "U" : "0", 
    "U'": "000", 
    "D" : "111", 
    "D'": "1", 
    "L" : "2", 
    "L'": "222", 
    "B" : "4", 
    "B'": "444", 
    "F" : "555",
...
┌──(user@kali)-[/media/sf_CTFs/technion/Sliding_2]
└─$ python3 solve.py
FRLDUDBUDBBUFRR

### exploitation: Solution (command 3)

Let's run the binary file: So we need to provide a key. Let's open the executable with Ghidra and check the decompilation output. This is the main function: We can see that it reads an input of up to 300 characters. For each character, it calls char_to_int_05: This function reveals that the expected input is composed of digits 0-5. It simply converts the ASCII digits to integers. After the conversion, each integer is handled using some complex logic: Finally, the computed output is verified: So

```c
int char_to_int_05(char param_1)
{
  int iVar1;
  
  iVar1 = param_1 + -0x30;
  if ((iVar1 < 0) || (5 < iVar1)) {
    iVar1 = -1;
  }
  return iVar1;
}
```

**Expected:** >>> [k + j *3 for j in range(3) for k in range(3)]
[0, 1, 2, 3, 4, 5, 6, 7, 8]
...
50
40 10 30 20
   60
...
import kociemba
import itertools

# kociemba accepts the input in the order of {U, R, F, D, L, B}

faces = [
            [0x03, 0x05, 0x02,   0x06, 0x01, 0x06,   0x04, 0x01, 0x06], # 5 | 50 | U
            [0x04, 0x04, 0x01,   0x03, 0x05, 0x05,   0x05, 0x06, 0x06], # 3 | 30 | R
            [0x06, 0x02, 0x02,   0x04, 0x03, 0x02,   0x05, 0x04, 0x04], # 1 | 10 | F
            [0x03, 0x02, 0x01,   0x05, 0x06, 0x03,   0x02, 0x05, 0x05], # 6 | 60 | D
            [0x02, 0x02, 0x05,   0x01, 0x02, 0x01,   0x06, 0x01, 0x01], # 4 | 40 | L
            [0x04, 0x06, 0x01,   0x04, 0x04, 0x03,   0x03, 0x03, 0x03], # 2 | 20 | B
        ]
          
color_id_to_encoding = {
    1: 'U',
    2: 'L',
    3: 'F',
    4: 'B',
    5: 'R',
    6: 'D'
}

"""
Move mapping
0 -> U
1 -> D'
2 -> L
3 -> R'
4 -> B
5 -> F'
"""
moves = {
    "R" : "333", 
    "R'": "3",
    "U" : "0", 
    "U'": "000", 
    "D" : "111", 
    "D'": "1", 
    "L" : "2", 
    "L'": "222", 
    "B" : "4", 
    "B'": "444", 
    "F" : "555",
...
┌──(user@kali)-[/media/sf_CTFs/technion/Sliding_2]
└─$ python3 solve.py
FRLDUDBUDBBUFRR

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion/Sliding_2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Sliding_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
