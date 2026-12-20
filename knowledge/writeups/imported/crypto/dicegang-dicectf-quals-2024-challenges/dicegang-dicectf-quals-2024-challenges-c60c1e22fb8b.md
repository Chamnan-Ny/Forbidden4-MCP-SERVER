# winter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C50A7D16AB0F44F6`
> Repository: dicegang/dicectf-quals-2024-challenges
> Original path: crypto/winter/solve.py
> Source: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/crypto/winter/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2024 Challenges
**Difficulty:** 

## Description

import os from hashlib import sha256 from tqdm import tqdm msg = os.urandom(32) for _ in tqdm(range(2**32)): m = sha256(msg).digest() for n in m: if n >= 128: break else: print('low', msg.hex()) for n in m: if n <= 128: break else: print('high', msg.hex()) msg = m

## Concept

import os from hashlib import sha256 from tqdm import tqdm msg = os.urandom(32) for _ in tqdm(range(2**32)): m = sha256(msg).digest() for n in m: if n >= 128: break else: print('low', msg.hex()) for n in m: if n <= 128: break else: print('high', msg.hex()) msg = m

## Objective

Use the documented winter script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- winter
- crypto
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

import os from hashlib import sha256 from tqdm import tqdm msg = os.urandom(32) for _ in tqdm(range(2**32)): m = sha256(msg).digest() for n in m: if n >= 128: break else: print('low', msg.hex()) for n in m: if n <= 128: break else: print('high', msg.hex()) msg = m

**Expected:** The script's inputs and assumptions match the target.

### exploitation: winter

Run the documented winter script with challenge-specific values.

```python
# import os
# from hashlib import sha256
# from tqdm import tqdm

# msg = os.urandom(32)
# for _ in tqdm(range(2**32)):
# 	m = sha256(msg).digest()
# 	for n in m:
# 		if n >= 128:
# 			break
# 	else:
# 		print('low', msg.hex())
# 	for n in m:
# 		if n <= 128:
# 			break
# 	else:
# 		print('high', msg.hex())
# 	msg = m

from pwn import process, remote
from server import Wots

low = '86c3384427915fcf838d8b4983d17e441a08b1d8977df45aa1055d9dace0baeb'
high = '77495be1984783379b67274507be5d43dea544c17348c5c43fa36e74b58c77de'

io = process(['python', 'server.py'])

io.sendlineafter(': ', high.encode())
io.recvuntil(': ')
sig1 = bytes.fromhex(io.recvline().decode())

m1 = Wots.hash(bytes.fromhex(low), 1)
m2 = Wots.hash(bytes.fromhex(high), 1)
chunks = [sig1[i:i+32] for i in range(0, len(sig1), 32)]
sig2 = b''.join([Wots.hash(x, n2 - n1) for x, n1, n2 in zip(chunks, m1, m2)])

io.sendlineafter(': ', low.encode())
io.sendlineafter(': ', sig2.hex().encode())
io.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2024-challenges`
- Path: `crypto/winter/solve.py`
- Commit: `d7f5441edb95f3a98cb49e61b1a608938dacb2a0`
- URL: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/crypto/winter/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
