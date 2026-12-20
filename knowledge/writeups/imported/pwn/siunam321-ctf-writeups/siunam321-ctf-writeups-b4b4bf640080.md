# Math Trap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C095B033CEB13519`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Prog/Math-Trap/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Prog/Math-Trap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

279 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

279 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Math Trap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

netcat, python, pwntools

## Phases

### flag_recovery: Find the flag

In this challenge, we can nc into the instance machine: In here, we need to calculate some math equations. To automate that, we can write a Python script: However, when I saw the flag, it shuts down my VM :( Then, I fired up OBS to record and catch the flag: https://github.com/siunam321/CTF-Writeups/assets/104430134/54acf4a3-de31-4f1f-b550-907a51129b05 Nice troll in the shutdown command lmao :D (This is because the evil equation was parsed to eval()) Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|16:49:53(HKT)]
└> nc static-01.heroctf.fr 8000
Can you calculate these for me ?

70 // 98
=0
Too slow
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|17:21:56(HKT)]
└> python3 solve.py 
[+] Opening connection to static-01.heroctf.fr on port 8000: Done
[DEBUG] Received 0x2b bytes:
    b'Can you calculate these for me ?\n'
    b'\n'
    b'51 - 53\n'
    b'='
[DEBUG] Sent 0x3 bytes:
    b'-2\n'
[DEBUG] Received 0xb bytes:
    b'\n'
    b'44 - 100\n'
    b'='
[DEBUG] Sent 0x4 bytes:
    b'-56\n'
[DEBUG] Received 0x9 bytes:
    b'\n'
    b'8 * 58\n'
    b'='
b'\n'
[DEBUG] Sent 0x4 bytes:
    b'464\n'
[DEBUG] Received 0xa bytes:
    b'\n'
    b'36 - 29\n'
    b'='
b'\n'
[DEBUG] Sent 0x2 bytes:
    b'7\n'
[...]

### flag_recovery: Find the flag (command 2)

In this challenge, we can nc into the instance machine: In here, we need to calculate some math equations. To automate that, we can write a Python script: However, when I saw the flag, it shuts down my VM :( Then, I fired up OBS to record and catch the flag: https://github.com/siunam321/CTF-Writeups/assets/104430134/54acf4a3-de31-4f1f-b550-907a51129b05 Nice troll in the shutdown command lmao :D (This is because the evil equation was parsed to eval()) Flag: <REDACTED_FLAG>

```py
#!/usr/bin/env python3
from pwn import *

def solveTheFirstEquation(r):
    # Can you calculate these for me ?\n\n
    r.recvuntil(b'?\n\n')
    solveEquation(r)
    r.recvuntil(b'\n')

def solveEquation(r):
    # 78 * 72
    equation = r.recvline().decode()
    answer = str(eval(equation)).encode('utf-8')
    r.sendlineafter(b'=', answer)

if __name__ == '__main__':
    context.log_level = 'debug'
    HOST = 'static-01.heroctf.fr'
    PORT = 8000
    r = remote(HOST, PORT)

    for i in range(500):
        if i == 0:
            solveTheFirstEquation(r)
        else:
            solveEquation(r)
            print(r.recvline())
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|17:21:56(HKT)]
└> python3 solve.py 
[+] Opening connection to static-01.heroctf.fr on port 8000: Done
[DEBUG] Received 0x2b bytes:
    b'Can you calculate these for me ?\n'
    b'\n'
    b'51 - 53\n'
    b'='
[DEBUG] Sent 0x3 bytes:
    b'-2\n'
[DEBUG] Received 0xb bytes:
    b'\n'
    b'44 - 100\n'
    b'='
[DEBUG] Sent 0x4 bytes:
    b'-56\n'
[DEBUG] Received 0x9 bytes:
    b'\n'
    b'8 * 58\n'
    b'='
b'\n'
[DEBUG] Sent 0x4 bytes:
    b'464\n'
[DEBUG] Received 0xa bytes:
    b'\n'
    b'36 - 29\n'
    b'='
b'\n'
[DEBUG] Sent 0x2 bytes:
    b'7\n'
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Prog/Math-Trap/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Prog/Math-Trap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
