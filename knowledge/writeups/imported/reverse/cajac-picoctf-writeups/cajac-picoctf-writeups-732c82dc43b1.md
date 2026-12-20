# Picker I

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C117632C2966479`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/Picker_I.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_I.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/400

## Concept

Challenge link: https://learn.cylabacademy.org/library/400

## Objective

Reproduce the documented solution for Picker I and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Study the source code
- Study the source code (command 2)
- Study the source code (command 3)

## Tools

netcat, python, file, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/400

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
This service can provide you with a random number, but can it do anything else?

Connect to the program with netcat:
`$ nc saturn.picoctf.net 58059`

Hints:
 1. Can you point the program to a function that does something useful for you?

### exploitation: Study the source code

Let's start by studying the "main" part of the python program. Then check the getRandomNumber function The comment is referring to this XKCD comic strip. More interesting is this win function which output the flag as hex values.

```python
while(True):
  try:
    print('Try entering "getRandomNumber" without the double quotes...')
    user_input = input('==> ')
    eval(user_input + '()')
  except Exception as e:
    print(e)
```

**Expected:** output the flag as hex values.

### exploitation: Study the source code (command 2)

Let's start by studying the "main" part of the python program. Then check the getRandomNumber function The comment is referring to this XKCD comic strip. More interesting is this win function which output the flag as hex values.

```python
def getRandomNumber():
  print(4)  # Chosen by fair die roll.
            # Guaranteed to be random.
            # (See XKCD)
```

**Expected:** output the flag as hex values.

### exploitation: Study the source code (command 3)

Let's start by studying the "main" part of the python program. Then check the getRandomNumber function The comment is referring to this XKCD comic strip. More interesting is this win function which output the flag as hex values.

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

**Expected:** output the flag as hex values.

### analysis: Do a test run

Next let's explore the program behavior by running it

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_I]
└─$ nc saturn.picoctf.net 58059
Try entering "getRandomNumber" without the double quotes...
==> getRandomNumber
4
```

### flag_recovery: Get the encoded flag

Now let's call the win function instead to get the flag We have the flag hexadecimal encoded.

```bash
Try entering "getRandomNumber" without the double quotes...
==> win
0x70 0x69 0x63 0x6f 0x43 0x54 0x46 0x7b 0x34 0x5f 0x64 0x31 0x34 0x6d 0x30 0x6e 0x64 0x5f 0x31 0x6e 0x5f 0x37 0x68 0x33 0x5f 0x72 0x30 0x75 0x67 0x68 0x5f 0x36 0x65 0x30 0x34 0x34 0x34 0x30 0x64 0x7d
```

### flag_recovery: Get the plaintext flag

Finally, we need to decode the flag. This can be done with CyberChef's 'From Hex' recipe) or with a python script. Let's also write a python script called decode.py Then set the script file as executable and run it to get the flag For additional information, please see the references below.

```python
#!/usr/bin/python

# Create an array of the hex string numbers
enc_flag_array = "0x70 0x69 0x63 0x6f 0x43 0x54 0x46 0x7b 0x34 0x5f 0x64 0x31 0x34 0x6d 0x30 0x6e 0x64 0x5f 0x31 0x6e 0x5f 0x37 0x68 0x33 0x5f 0x72 0x30 0x75 0x67 0x68 0x5f 0x36 0x65 0x30 0x34 0x34 0x34 0x30 0x64 0x7d".split()

# Convert to numbers
num_array = map(lambda x: int(x, 16), enc_flag_array)

# Convert to chars
char_array = map(chr, num_array)

# Join and print the flag
print(''.join(char_array))
```

### flag_recovery: Get the plaintext flag (command 2)

Finally, we need to decode the flag. This can be done with CyberChef's 'From Hex' recipe) or with a python script. Let's also write a python script called decode.py Then set the script file as executable and run it to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_I]
└─$ chmod a+x decode.py

┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Picker_I]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/Picker_I.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Picker_I.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
