# Picker II

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD9C67EA4BA6B23F`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/Picker_II.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_II.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/401

## Concept

Challenge link: https://learn.cylabacademy.org/library/401

## Objective

Reproduce the documented solution for Picker II and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Study the source code
- Study the source code (command 2)
- Study the source code (command 3)

## Tools

netcat, python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/401

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you figure out how this program works to get the flag?

Connect to the program with netcat:
`$ nc saturn.picoctf.net 59461`

Hints:
 1. Can you do what win does with your input to the program?

### exploitation: Study the source code

Let's start by studying the "main" part of the python program. The filter function is new and will make things somewhat harder for us The win function is the same as in the previous 'Picker I' challenge

```python
while(True):
  try:
    user_input = input('==> ')
    if( filter(user_input) ):
      eval(user_input + '()')
    else:
      print('Illegal input')
  except Exception as e:
    print(e)
```

### exploitation: Study the source code (command 2)

Let's start by studying the "main" part of the python program. The filter function is new and will make things somewhat harder for us The win function is the same as in the previous 'Picker I' challenge

```python
def filter(user_input):
  if 'win' in user_input:
    return False
  return True
```

### exploitation: Study the source code (command 3)

Let's start by studying the "main" part of the python program. The filter function is new and will make things somewhat harder for us The win function is the same as in the previous 'Picker I' challenge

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

### analysis: Do a test run

Let's try to call the win function directly

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_II]
└─$ nc saturn.picoctf.net 59461
==> win
Illegal input
==> Win
name 'Win' is not defined
```

### flag_recovery: Get the flag

Finally, let's read the flag directly as suggested in the hint For additional information, please see the references below.

```bash
==> print(open('flag.txt', 'r').read())
<REDACTED_FLAG>
'NoneType' object is not callable
==>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/Picker_II.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_II.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
