# HashingJobApp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A4C3B1290250243`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/HashingJobApp.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/HashingJobApp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Beginner PicoMini 2022
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/243

## Concept

Challenge link: https://learn.cylabacademy.org/library/243

## Objective

Reproduce the documented solution for HashingJobApp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Manual solution
- Manual solution (command 2)
- Manual solution (command 3)

## Tools

netcat, python, pwntools

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/243

**Expected:** Level: Easy
Points: 40
Tags: Beginner picoMini 2022, General Skills, hashing, nc, shell, Python
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
If you want to hash with the best, beat this test!

nc saturn.picoctf.net 55823

Hints:
1. You can use a commandline tool or web app to hash text
2. Press Ctrl and c on your keyboard to close your connection and return to the command prompt.

### exploitation: Manual solution

Let's start by connecting to the server You are expected to hash the text. This can be done with an online service such as Tools 4 noobs or the tool md5sum as shown below. Open a separate windows and run Note that the -n parameter is important. This prevents a trailing newline (which is the default) to be added which will change the hash. Copy the hash (the long hexadecimal number) and paste it in as the answer. You need to be rather fast or otherwise the server disconnects you After you have be

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/HashingJobApp]
└─$ nc saturn.picoctf.net 55823
Please md5 hash the text between quotes, excluding the quotes: 'Greenpeace'
Answer:
```

**Expected:** shown below.

### exploitation: Manual solution (command 2)

Let's start by connecting to the server You are expected to hash the text. This can be done with an online service such as Tools 4 noobs or the tool md5sum as shown below. Open a separate windows and run Note that the -n parameter is important. This prevents a trailing newline (which is the default) to be added which will change the hash. Copy the hash (the long hexadecimal number) and paste it in as the answer. You need to be rather fast or otherwise the server disconnects you After you have be

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/HashingJobApp]
└─$ echo -n 'Greenpeace' | md5sum
7628ecff54896cb076074261828e6623  -
```

**Expected:** shown below.

### exploitation: Manual solution (command 3)

Let's start by connecting to the server You are expected to hash the text. This can be done with an online service such as Tools 4 noobs or the tool md5sum as shown below. Open a separate windows and run Note that the -n parameter is important. This prevents a trailing newline (which is the default) to be added which will change the hash. Copy the hash (the long hexadecimal number) and paste it in as the answer. You need to be rather fast or otherwise the server disconnects you After you have be

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/HashingJobApp]
└─$ nc saturn.picoctf.net 55823
Please md5 hash the text between quotes, excluding the quotes: 'Helen Keller'
Answer:
Time's up. Press Ctrl-C to disconnect. Feel free to reconnect and try again.
```

**Expected:** shown below.

### exploitation: Automated solution with pwntools

A timed challenge like this is nice to automate with pwntools. Let's write a small Python script called pwn_solve.py that solves this challenge for us Then I run my virtual Python environment with pwntools to get the flag For additional information, please see the references below.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

import hashlib
from pwn import *
import re

SERVER = 'saturn.picoctf.net'
PORT = 55823

def generateHash(word): 
    return hashlib.md5(word.encode()).hexdigest()

conn = remote(SERVER, PORT)
for i in range(3):
    question = conn.recvline().decode().strip()
    word = re.findall('Please md5 hash the text between quotes, excluding the quotes: \'(.*)\'', question)[0]
    answer = conn.recvline()
    hash = generateHash(word).encode()
    conn.sendline(hash)
    hashline = conn.recvline()
    correct = conn.recvline()
flag = conn.recvline().decode().strip()
conn.close()
print(flag)
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/HashingJobApp]
└─$ ~/python_venvs/pwntools/bin/python3  ./pwn_solve.py
[+] Opening connection to saturn.picoctf.net on port 55823: Done
[*] Closed connection to saturn.picoctf.net port 55823
<REDACTED_FLAG>

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/HashingJobApp.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/HashingJobApp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
