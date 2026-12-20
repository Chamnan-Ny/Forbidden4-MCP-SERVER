# Serpentine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2AE27EC127323CE`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/Serpentine.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Serpentine.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/251

## Concept

Challenge link: https://learn.cylabacademy.org/library/251

## Objective

Reproduce the documented solution for Serpentine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/251

**Expected:** Level: Medium
Points: 50
Tags: Beginner picoMini 2022, General Skills, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Find the flag in the Python script!

Download Python script

Hints:
1. Try running the script and see what happens
2. In the webshell, try examining the script with a text editor like nano
3. To exit nano, press Ctrl and x and follow the on-screen prompts.
4. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with looking at the script. The script looks like this (with some empty lines removed) A somewhat long script. The most interesting parts are the print_flag function And the fact that it's never called Let's correct this Oops! message to print the flag instead The we run the script to get the flag

```python
import random
import sys

def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)        
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])

flag_enc = chr(0x15) + chr(0x07) + chr(0x08) + chr(0x06) + chr(0x27) + chr(0x21) + chr(0x23) + chr(0x15) + chr(0x5c) + chr(0x01) + chr(0x57) + chr(0x2a) + chr(0x17) + chr(0x5e) + chr(0x5f) + chr(0x0d) + chr(0x3b) + chr(0x19) + chr(0x56) + chr(0x5b) + chr(0x5e) + chr(0x36) + chr(0x53) + chr(0x07) + chr(0x51) + chr(0x18) + chr(0x58) + chr(0x05) + chr(0x57) + chr(0x11) + chr(0x3a) + chr(0x0f) + chr(0x0a) + chr(0x5b) + chr(0x57) + chr(0x41) + chr(0x55) + chr(0x0c) + chr(0x59) + chr(0x14)

def print_flag():
  flag = str_xor(flag_enc, 'enkidu')
  print(flag)

def print_encouragement():
  encouragements = ['You can do it!', 'Keep it up!', 
                    'Look how far you\'ve come!']
  choice = random.choice(range(0, len(encouragements)))
  print('\n-----------------------------------------------------')
  print(encouragements[choice])
  print('-----------------------------------------------------\n\n')

def main():

  print(
'''
    Y
  .-^-.
 /     \      .- ~ ~ -.
()     ()    /   _ _   `.                     _ _ _
 \_   _/    /  /     \   \                . ~  _ _  ~ .
   | |     /  /       \   \             .' .~       ~-. `.
   | |    /  /         )   )           /  /             `.`.
   \ \_ _/  /         /   /           /  /                `'
    \_ _ _.'         /   /           (  (
                    /   /             \  \\
                   /   /               \  \\
                  /   /                 )  )
                 (   (                 /  /
                  `.  `.             .'  /
                    `.   ~ - - - - ~   .'
                       ~ . _ _ _ _ . ~
'''
  )
  print('Welcome to the serpentine encourager!\n\n')
  
  while True:
    print('a) Print encouragement')
    print('b) Print flag')
    print('c) Quit\n')
    choice = input('What would you like to do? (a/b/c) ')
    
    if choice == 'a':
      print_encouragement()
      
    elif choice == 'b':
      print('\nOops! I must have misplaced the print_flag function! Check my source code!\n\n')
      
    elif choice == 'c':
      sys.exit(0)
      
    else:
      print('\nI did not understand "' + choice + '", input only "a", "b" or "c"\n\n')

if __name__ == "__main__":
  main()
```

### exploitation: Solution (command 2)

Let's start with looking at the script. The script looks like this (with some empty lines removed) A somewhat long script. The most interesting parts are the print_flag function And the fact that it's never called Let's correct this Oops! message to print the flag instead The we run the script to get the flag

```python
def print_flag():
  flag = str_xor(flag_enc, 'enkidu')
  print(flag)
```

### exploitation: Solution (command 3)

Let's start with looking at the script. The script looks like this (with some empty lines removed) A somewhat long script. The most interesting parts are the print_flag function And the fact that it's never called Let's correct this Oops! message to print the flag instead The we run the script to get the flag

```python
elif choice == 'b':
      print('\nOops! I must have misplaced the print_flag function! Check my source code!\n\n')
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/Serpentine.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/Serpentine.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
