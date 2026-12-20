# Nice netcat...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAB1C62985B4CDCE`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/General_Skills/Nice_netcat.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Nice_netcat.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/156 Below I offer two possible solutions: one manual with netcat and CyberChef and one fully automated with Python and pwntools.

## Concept

Challenge link: https://learn.cylabacademy.org/library/156 Below I offer two possible solutions: one manual with netcat and CyberChef and one fully automated with Python and pwntools.

## Objective

Reproduce the documented solution for Nice netcat... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Manual Solution
- Scripted Solution

## Tools

netcat, python, pwntools, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/156 Below I offer two possible solutions: one manual with netcat and CyberChef and one fully automated with Python and pwntools.

**Expected:** Level: Easy
Points: 15
Tags: picoCTF 2021, General Skills
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SYREAL

Description:
There is a nice program that you can talk to by using this command in a shell: 
$ nc mercury.picoctf.net 22902, but it doesn't speak English...

Hints:
1. You can practice using netcat with this picoGym problem: what's a netcat?
2. You can practice reading and writing ASCII with this picoGym problem: Let's Warm Up

### exploitation: Manual Solution

Let's start with connecting to the server with nc Oh, a bunch of numbers... Looking at the numbers we see that they are mainly numbers in the decimal range of 32-122, with the exception of the last 10. Therefore, they are most likely ASCII characters. To decode the flag we could use an online site such as CyberChef and use the 'From Decimal' recipe. Enter 'decimal' in the Operations search bar, then drag and drop the From Decimal to the Recipe. Change the Delimiter to Line feed, copy the numbers

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Nice_netcat]
└─$ nc mercury.picoctf.net 22902
112
105
99
111
67
84
70
123
103
48
48
100
95
107
49
116
116
121
33
95
110
49
99
51
95
107
49
116
116
121
33
95
100
51
100
102
100
54
100
102
125
10
```

**Expected:** we see that they are mainly numbers in the decimal range of 32-122, with the exception of the last 10.

### exploitation: Scripted Solution

Alternatively, we can script everything with the help of pwntools Then run the script to get the flag For additional information, please see the references below.

```python
#!/usr/bin/python

from pwn import *

SERVER = 'mercury.picoctf.net'
PORT = 22902

io = remote(SERVER, PORT)    
numbers = io.recvallS()
num_str_array = numbers.split('\n')[:-1]
int_array = map(lambda x: int(x.strip()), num_str_array)
char_array = map(chr, int_array)
print(''.join(char_array))
io.close()
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/General_Skills/Nice_netcat]
└─$ ~/python_venvs/pwntools/bin/python solve.py
[+] Opening connection to mercury.picoctf.net on port 22902: Done
[+] Receiving all data: Done (190B)
[*] Closed connection to mercury.picoctf.net port 22902
<REDACTED_FLAG>

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/General_Skills/Nice_netcat.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/General_Skills/Nice_netcat.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
