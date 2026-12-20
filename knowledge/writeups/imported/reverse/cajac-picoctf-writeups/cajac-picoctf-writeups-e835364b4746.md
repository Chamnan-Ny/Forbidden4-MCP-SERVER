# Picker III

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA8579CF23B22957`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/Picker_III.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_III.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/402

## Concept

Challenge link: https://learn.cylabacademy.org/library/402

## Objective

Reproduce the documented solution for Picker III and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Study the source code
- Study the source code (command 2)
- Study the source code (command 3)

## Tools

netcat, python, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/402

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you figure out how this program works to get the flag?

Connect to the program with netcat:
`$ nc saturn.picoctf.net 60097`

Hints:
(None)

### exploitation: Study the source code

This time the python script is a bit larger. Let's start by looking at the "main" part One of the functions is the win function However, the win function is not available in the function table

```python
import re

USER_ALIVE = True
FUNC_TABLE_SIZE = 4
FUNC_TABLE_ENTRY_SIZE = 32
CORRUPT_MESSAGE = 'Table corrupted. Try entering \'reset\' to fix it'

func_table = ''

reset_table()
 
while(USER_ALIVE):
  choice = input('==> ')
  if( choice == 'quit' or choice == 'exit' or choice == 'q' ):
    USER_ALIVE = False
  elif( choice == 'help' or choice == '?' ):
    help_text()
  elif( choice == 'reset' ):
    reset_table()
  elif( choice == '1' ):
    call_func(0)
  elif( choice == '2' ):
    call_func(1)
  elif( choice == '3' ):
    call_func(2)
  elif( choice == '4' ):
    call_func(3)
  else:
    print('Did not understand "'+choice+'" Have you tried "help"?')
```

### exploitation: Study the source code (command 2)

This time the python script is a bit larger. Let's start by looking at the "main" part One of the functions is the win function However, the win function is not available in the function table

```python
def win():
  # This line will not work locally unless you create your own 'flag.txt' in
  #   the same directory as this script
  flag = open('flag.txt', 'r').read()
  #flag = flag[:-1]
  flag = flag.strip()
  str_flag = ''
  for c in flag:
    str_flag += str(hex(ord(c))) + ' '
  print(str_flag)
```

### exploitation: Study the source code (command 3)

This time the python script is a bit larger. Let's start by looking at the "main" part One of the functions is the win function However, the win function is not available in the function table

```python
def reset_table():
  global func_table
 
  # This table is formatted for easier viewing, but it is really one line
  func_table = \
'''\
print_table                     \
read_variable                   \
write_variable                  \
getRandomNumber                 \
'''
```

### analysis: Do a test run

Next let's explore the program behavior by running it as intended

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_III]
└─$ nc saturn.picoctf.net 60097
==> 1
1: print_table
2: read_variable
3: write_variable
4: getRandomNumber
==> 4
4
==> 2
Please enter variable name to read: func_table
print_table                     read_variable                   write_variable                  getRandomNumber
==>
```

### flag_recovery: Rewrite the function table to get the encoded flag

Now, let's try to overwrite the function table Hhm, that didn't work. We need to study the format of the func_table in more detail. Remember the global variables in the beginning of the script? Also, see the check_table function So the total length of the function table needs to be 32*4 = 128 bytes. Create a 128-byte string with the letters 'win' left-aligned Then copy-and-paste this as input to the func_table variable. Then "call" the first function in the function table to get the encoded flag

```bash
==> 3
Please enter variable name to write: func_table
Please enter new value of variable: "win   read_variable   write_variable   getRandomNumber"
==> 1
Table corrupted. Try entering 'reset' to fix it
==> reset
```

### flag_recovery: Rewrite the function table to get the encoded flag (command 2)

Now, let's try to overwrite the function table Hhm, that didn't work. We need to study the format of the func_table in more detail. Remember the global variables in the beginning of the script? Also, see the check_table function So the total length of the function table needs to be 32*4 = 128 bytes. Create a 128-byte string with the letters 'win' left-aligned Then copy-and-paste this as input to the func_table variable. Then "call" the first function in the function table to get the encoded flag

```python
FUNC_TABLE_SIZE = 4
FUNC_TABLE_ENTRY_SIZE = 32
CORRUPT_MESSAGE = 'Table corrupted. Try entering \'reset\' to fix it'
```

### flag_recovery: Rewrite the function table to get the encoded flag (command 3)

Now, let's try to overwrite the function table Hhm, that didn't work. We need to study the format of the func_table in more detail. Remember the global variables in the beginning of the script? Also, see the check_table function So the total length of the function table needs to be 32*4 = 128 bytes. Create a 128-byte string with the letters 'win' left-aligned Then copy-and-paste this as input to the func_table variable. Then "call" the first function in the function table to get the encoded flag

```python
def check_table():
  global func_table

  if( len(func_table) != FUNC_TABLE_ENTRY_SIZE * FUNC_TABLE_SIZE):
    return False

  return True
```

### flag_recovery: Get the plaintext flag

Finally, to get the plaintext flag you can use either CyberChef or the decode.py script as in the Picker I challenge challenge. Another way to get the flag is to use sed and xxd as below. With sed you substitute (with the s-command) '0x' and spaces with "nothing", effectively removing them. And then xxd will reverse (-r) the hexdump and output it in plain format (-p). For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_III]
└─$ echo "0x70 0x69 0x63 0x6f 0x43 0x54 0x46 0x7b 0x37 0x68 0x31 0x35 0x5f 0x31 0x35 0x5f 0x77 0x68 0x34 0x37 0x5f 0x77 0x33 0x5f 0x67 0x33 0x37 0x5f 0x77 0x31 0x37 0x68 0x5f 0x75 0x35 0x33 0x72 0x35 0x5f 0x31 0x6e 0x5f 0x63 0x68 0x34 0x72 0x67 0x33 0x5f 0x61 0x31 0x38 0x36 0x66 0x39 0x61 0x63 0x7d" | sed 's/0x//g'

70 69 63 6f 43 54 46 7b 37 68 31 35 5f 31 35 5f 77 68 34 37 5f 77 33 5f 67 33 37 5f 77 31 37 68 5f 75 35 33 72 35 5f 31 6e 5f 63 68 34 72 67 33 5f 61 31 38 36 66 39 61 63 7d

┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_III]
└─$ echo "0x70 0x69 0x63 0x6f 0x43 0x54 0x46 0x7b 0x37 0x68 0x31 0x35 0x5f 0x31 0x35 0x5f 0x77 0x68 0x34 0x37 0x5f 0x77 0x33 0x5f 0x67 0x33 0x37 0x5f 0x77 0x31 0x37 0x68 0x5f 0x75 0x35 0x33 0x72 0x35 0x5f 0x31 0x6e 0x5f 0x63 0x68 0x34 0x72 0x67 0x33 0x5f 0x61 0x31 0x38 0x36 0x66 0x39 0x61 0x63 0x7d" | sed 's/0x//g' | sed 's/ //g'

7069636f4354467b376831355f31355f776834375f77335f6733375f773137685f75353372355f316e5f6368347267335f61313836663961637d

┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_III]
└─$ echo "0x70 0x69 0x63 0x6f 0x43 0x54 0x46 0x7b 0x37 0x68 0x31 0x35 0x5f 0x31 0x35 0x5f 0x77 0x68 0x34 0x37 0x5f 0x77 0x33 0x5f 0x67 0x33 0x37 0x5f 0x77 0x31 0x37 0x68 0x5f 0x75 0x35 0x33 0x72 0x35 0x5f 0x31 0x6e 0x5f 0x63 0x68 0x34 0x72 0x67 0x33 0x5f 0x61 0x31 0x38 0x36 0x66 0x39 0x61 0x63 0x7d" | sed 's/0x//g' | sed 's/ //g' | xxd -r -p
<REDACTED_FLAG>
```

**Expected:** output it in plain format (-p).

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/Picker_III.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_III.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
