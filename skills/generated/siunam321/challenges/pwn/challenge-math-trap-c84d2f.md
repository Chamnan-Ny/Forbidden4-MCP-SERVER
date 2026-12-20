---
id: challenge-math-trap-c84d2f
name: Math Trap
description: 279 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: pwn
triggers: [math trap, general, heroctf v 5, math, trap]
tools: [netcat, python, pwntools]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b4b4bf640080
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Math Trap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b4b4bf640080.json` (`TECH-C095B033CEB13519`)
**Source validation:** `imported`

## When to use

- Math Trap
- general
- HeroCTF V 5

## Steps

### 1. Find the flag

In this challenge, we can nc into the instance machine: In here, we need to calculate some math equations. To automate that, we can write a Python script: However, when I saw the flag, it shuts down my VM :( Then, I fired up OBS to record and catch the flag: https://github.com/siunam321/CTF-Writeups/assets/104430134/54acf4a3-de31-4f1f-b550-907a51129b05 Nice troll in the shutdown command lmao :D (This is because the evil equation was parsed to eval()) Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|16:49:53(HKT)]
└> nc static-01.heroctf.fr 8000
Can you calculate these for me ?

70 // 98
=0
Too slow
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|17:21:56(HKT)] └> python3 solve.py [+] Opening connection to static-01.heroctf.fr on port 8000: Done [DEBUG] Received 0x2b bytes: b'Can you calculate these for me ?\n' b'\n' b'51 - 53\n' b'=' [DEBUG] Sent 0x3 bytes: b'-2\n' [DEBUG] Received 0xb bytes: b'\n' b'44 - 100\n' b'=' [DEBUG] Sent 0x4 bytes: b'-56\n' [DEBUG] Received 0x9 bytes: b'\n' b'8 * 58\n' b'=' b'\n' [DEBUG] Sent 0x4 bytes: b'464\n' [DEBUG] Received 0xa bytes: b'\n' b'36

### 2. Find the flag (command 2)

In this challenge, we can nc into the instance machine: In here, we need to calculate some math equations. To automate that, we can write a Python script: However, when I saw the flag, it shuts down my VM :( Then, I fired up OBS to record and catch the flag: https://github.com/siunam321/CTF-Writeups/assets/104430134/54acf4a3-de31-4f1f-b550-907a51129b05 Nice troll in the shutdown command lmao :D (This is because the evil equation was parsed to eval()) Flag: <REDACTED_FLAG>

```python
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

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Prog/Math-Trap)-[2023.05.13|17:21:56(HKT)] └> python3 solve.py [+] Opening connection to static-01.heroctf.fr on port 8000: Done [DEBUG] Received 0x2b bytes: b'Can you calculate these for me ?\n' b'\n' b'51 - 53\n' b'=' [DEBUG] Sent 0x3 bytes: b'-2\n' [DEBUG] Received 0xb bytes: b'\n' b'44 - 100\n' b'=' [DEBUG] Sent 0x4 bytes: b'-56\n' [DEBUG] Received 0x9 bytes: b'\n' b'8 * 58\n' b'=' b'\n' [DEBUG] Sent 0x4 bytes: b'464\n' [DEBUG] Received 0xa bytes: b'\n' b'36

## Placeholders to review

`HKT`, `HOST`, `PORT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
