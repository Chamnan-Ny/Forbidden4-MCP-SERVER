# Based

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-461DF0BFA68FC297`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/General_Skills/Based.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Based.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/35

## Concept

Challenge link: https://learn.cylabacademy.org/library/35

## Objective

Reproduce the documented solution for Based and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Write a Python script
- Get the flag

## Tools

netcat, python, pwntools, strings

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/35

**Expected:** Level: Medium
Tags: picoCTF 2019, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ALEX FULTON/DANIEL TUNITIS
 
Description:
To get truly 1337, you must understand different data encodings, such as hexadecimal or binary. 

Can you get the flag from this program to prove you are on the way to becoming 1337? 

Connect with nc jupiter.challenges.picoctf.org 29221.

Hints:
1. I hear python can convert things.
2. It might help to have multiple windows open.

### exploitation: Solution

Let's connect to the server and see what happens: Solving this manually will be tedious so let's automate it with the help of pwntools. Also note the 5 letter word light is printed before the question. This looks like a bug that print the correct answer!

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Based]
└─$ nc jupiter.challenges.picoctf.org 29221
Let us see how data is stored
light
Please give the 01101100 01101001 01100111 01101000 01110100 as a word.
...
you have 45 seconds.....

Input:
Too slow!
```

### analysis: Write a Python script

The final script looks like this

```python
#!/usr/bin/python

from pwn import *

PORT = 29221
SERVER = 'jupiter.challenges.picoctf.org'

# Set output level (critical, error, warning, info (default), debug)
context.log_level = "warning"

io = remote(SERVER, PORT)

# Please give the  as a word.
# There seems to be a bug that prints the correct answer before the question!
io.recvuntil(b'Let us see how data is stored\n')
answer = io.recvlineS(keepends = False)
log.info(f"First question answer: {answer}")
io.sendlineafter(b'Input:\n', answer.encode('ascii'))   

# Please give me the  as a word.
io.recvuntil(b'Please give me the  ')
octal_str = io.recvuntil(b'as a word.\n').rstrip().decode()
octal_array = octal_str.split()[:-3]
answer = ""
for item in octal_array:
    answer += chr(int(item, 8))
log.info(f"Second question answer: {answer}")
io.sendlineafter(b'Input:\n', answer.encode('ascii'))

# Please give me the  as a word.
io.recvuntil(b'Please give me the ')
hex_str = io.recvuntil(b'as a word.\n').rstrip().decode()
answer = bytearray.fromhex(hex_str.split()[0]).decode()
log.info(f"Third question answer: {answer}")
io.sendlineafter(b'Input:\n', answer.encode('ascii'))

Youve_beaten = io.recvuntilS(b'\n')
flag = io.recvuntilS(b'\n')
print(flag)

io.close()
```

### flag_recovery: Get the flag

Then we run the script to get the flag. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/General_Skills/Based]
└─$ ~/python_venvs/pwntools/bin/python get_flag.py
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/General_Skills/Based.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/General_Skills/Based.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
