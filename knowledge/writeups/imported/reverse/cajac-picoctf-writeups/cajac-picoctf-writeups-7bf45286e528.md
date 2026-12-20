# weirdSnake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0976D21FEAFF77C`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Reverse_Engineering/weirdSnake.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/weirdSnake.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/428

## Concept

We start with some basic analysis of the file Based on the challenge description this is likely the output of the Python dis module.

## Objective

Reproduce the documented solution for weirdSnake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Overview of the output
- Line 1

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/428

**Expected:** Level: Medium
Points: 300
Tags: picoCTF 2024, Reverse Engineering, Python, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Junias Bonou
 
Description:
I have a friend that enjoys coding and he hasn't stopped talking about a snake recently

He left this file on my computer and dares me to uncover a secret phrase from it. Can you assist?
 
Hints:
1. Download and try to reverse the python bytecode.
2. https://docs.python.org/3/library/dis.html

### analysis: Basic file analysis

We start with some basic analysis of the file Based on the challenge description this is likely the output of the Python dis module.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/weirdSnake]
└─$ file snake
snake: ASCII text

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/weirdSnake]
└─$ cat snake
  1           0 LOAD_CONST               0 (4)
              2 LOAD_CONST               1 (54)
              4 LOAD_CONST               2 (41)
              6 LOAD_CONST               3 (0)
              8 LOAD_CONST               4 (112)
             10 LOAD_CONST               5 (32)
             12 LOAD_CONST               6 (25)
             14 LOAD_CONST               7 (49)
             16 LOAD_CONST               8 (33)
             18 LOAD_CONST               9 (3)
             20 LOAD_CONST               3 (0)
             22 LOAD_CONST               3 (0)
             24 LOAD_CONST              10 (57)
             26 LOAD_CONST               5 (32)
             28 LOAD_CONST              11 (108)
             30 LOAD_CONST              12 (23)
             32 LOAD_CONST              13 (48)
             34 LOAD_CONST               0 (4)
             36 LOAD_CONST              14 (9)
             38 LOAD_CONST              15 (70)
             40 LOAD_CONST              16 (7)
             42 LOAD_CONST              17 (110)
             44 LOAD_CONST              18 (36)
             46 LOAD_CONST              19 (8)
             48 LOAD_CONST              11 (108)
             50 LOAD_CONST              16 (7)
             52 LOAD_CONST               7 (49)
             54 LOAD_CONST              20 (10)
             56 LOAD_CONST               0 (4)
             58 LOAD_CONST              21 (86)
             60 LOAD_CONST              22 (43)
             62 LOAD_CONST              23 (105)
             64 LOAD_CONST              24 (114)
             66 LOAD_CONST              25 (91)
             68 LOAD_CONST               3 (0)
             70 LOAD_CONST              26 (71)
             72 LOAD_CONST              27 (106)
             74 LOAD_CONST              28 (124)
             76 LOAD_CONST              29 (93)
             78 LOAD_CONST              30 (78)
             80 BUILD_LIST              40
             82 STORE_NAME               0 (input_list)

  2          84 LOAD_CONST              31 ('J')
             86 STORE_NAME               1 (key_str)

  3          88 LOAD_CONST              32 ('_')
             90 LOAD_NAME                1 (key_str)
             92 BINARY_ADD
             94 STORE_NAME               1 (key_str)

  4          96 LOAD_NAME                1 (key_str)
             98 LOAD_CONST              33 ('o')
            100 BINARY_ADD
            102 STORE_NAME               1 (key_str)

  5         104 LOAD_NAME                1 (key_str)
            106 LOAD_CONST              34 ('3')
            108 BINARY_ADD
            110 STORE_NAME               1 (key_str)

  6         112 LOAD_CONST              35 ('t')
            114 LOAD_NAME                1 (key_str)
            116 BINARY_ADD
```

**Expected:** output of the Python dis module.

### analysis: Overview of the output

First we need some overview of how we should read/interpret the output: From left to right we have: The first 1 on the first line is the source code line number The second number (0 and 2) is the byte offsets into the bytecode Then we have the instruction/operation (LOAD_CONST) The rest of the values (operands) are specific to the instruction. For LOAD_CONST this is offset (value), i.e. The >> markers are jump targets and they mark loop tops/bottoms and branch destinations, which is a cue for wh

```python
input_list[0] = 4
input_list[1] = 54
```

**Expected:** 1           0 LOAD_CONST               0 (4)
              2 LOAD_CONST               1 (54)

### analysis: Line 1

Line 1 corresponds to an input_list and is rather straight forward

```python
input_list = [4,54,41,0,112,32,25,49,33,3,0,0,57,32,108,23,48,4,9,70,7,110,36,8,108,7,49,10,4,86,43,105,114,91,0,71,106,124,93,78]
```

### analysis: Line 2 - 6

Lines 2 through 6 sets the key_str variable. Note that characters are both prepended and appended! We can summarize this as

```python
key_str = 'J'
key_str = '_' + key_str
key_str = key_str + 'o'
key_str = key_str + '3'
key_str = 't' + key_str
```

### analysis: Line 2 - 6 (command 2)

Lines 2 through 6 sets the key_str variable. Note that characters are both prepended and appended! We can summarize this as

```python
key_str == "t_Jo3"
```

### analysis: Line 9

Here it gets tricker. To reconstruct line 9 we should look at both and Note the matching line numbers and hexadecimal address. The corresponding Python code is

```python
key_list = [ord(char) for char in key_str]
```

**Expected:** 9         120 LOAD_CONST              36 ( at 0x7f0be3d36d40, file "snake.py", line 9>)
            122 LOAD_CONST              37 ('')

...
Disassembly of  at 0x7f0be3d36d40, file "snake.py", line 9>:
  9           0 BUILD_LIST               0
              2 LOAD_FAST                0 (.0)

### analysis: Line 11 and 12

These lines is a bit easier than line 9 and corresponds to a while-statement. Note the destination bytecode offset of the lines and This corresponds to this code

```python
while len(key_list) < len(input_list):
    key_list.extend(key_list)
```

**Expected:** 160 JUMP_ABSOLUTE          134
...
148 POP_JUMP_IF_FALSE      162

### analysis: Line 15

Another tricky one were we need to take two sections into account. This corresponds to

```python
result = [a ^ b for a, b in zip(input_list, key_list)]
```

### analysis: Line 18

Finally, we have line 18 that corresponds to

```python
result_text = ''.join(map(chr, result))
```

### analysis: The total script

In total we have this script, were I have also added a statement to print the flag at the end and a shebang at the beginning.

```python
#!/usr/bin/python3

input_list = [4,54,41,0,112,32,25,49,33,3,0,0,57,32,108,23,48,4,9,70,7,110,36,8,108,7,49,10,4,86,43,105,114,91,0,71,106,124,93,78]

key_str = "t_Jo3"

key_list = [ord(char) for char in key_str]

while len(key_list) < len(input_list):
    key_list.extend(key_list)

result = [a ^ b for a, b in zip(input_list, key_list)]

result_text = ''.join(map(chr, result))

print(result_text)
```

### flag_recovery: Get the flag

Now all we have to do is run the script to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/weirdSnake]
└─$ ./script.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Reverse_Engineering/weirdSnake.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/weirdSnake.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
