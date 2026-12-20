# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A9CBB6FD3DC5590`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/blind_guess/challenge/solve.py
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/blind_guess/challenge/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

####### These 2 functions were shamelessly stolen from StealthyDev ##################################################################

## Concept

####### These 2 functions were shamelessly stolen from StealthyDev ##################################################################

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- crypto
- Python

## Tools

python, pwntools, sage

## Phases

### analysis: Review the documented script

####### These 2 functions were shamelessly stolen from StealthyDev ##################################################################

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
from sage.all import GF, matrix, vector
from operator import lshift, rshift
from random import setstate, getrandbits
from tqdm import trange
from pwn import process, context, remote

######## These 2 functions were shamelessly stolen from StealthyDev

def unxorshift(x, operator, shift, mask=0xFFFFFFFF):
    res = x
    for _ in range(32):
        res = x ^ (operator(res, shift) & mask)
    return res

def untemper(random_int):
    random_int = unxorshift(random_int, rshift, 18)
    random_int = unxorshift(random_int, lshift, 15, 0xefc60000)
    random_int = unxorshift(random_int, lshift,  7, 0x9d2c5680)
    random_int = unxorshift(random_int, rshift, 11)
    return random_int

###################################################################

def guess(bet, cards):
    io.sendlineafter(b'> ', b'play')
    io.sendlineafter(b': ', str(bet).encode())
    io.sendlineafter(b': ', ' '.join(DECK[int(c)] for c in cards).encode())

    raw   = io.recvline(False).decode()
    hand  = raw.split(': ')[1].split()
    total = raw.split('d ')[1].split()[0]
    return [*map(DECK.index, hand)], int(total)

def balance():
    io.recvuntil(b'balance: ')
    return int(io.recvline(False))

DECK = "🂡🂢🂣🂤🂥🂦🂧🂨🂩🂪🂫🂭🂮"
n = 10

#io = process(['pyenv', 'exec', 'python3', './main.py'])
io = remote("{target_ip}", 1337)
context.log_level = 'debug'

hands = []
col = [set(range(13)) for _ in range(n)]
M = []
i = 0
while i  ', b'buy flag')
io.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/blind_guess/challenge/solve.py`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/blind_guess/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
