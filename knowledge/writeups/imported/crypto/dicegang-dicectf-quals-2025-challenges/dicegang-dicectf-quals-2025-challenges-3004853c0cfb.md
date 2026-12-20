# winxy pistol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F97EEDEE887DC620`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: crypto/winxy-pistol/solve.py
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/crypto/winxy-pistol/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

# return process(['python', 'server.py'])

## Concept

# return process(['python', 'server.py'])

## Objective

Use the documented winxy pistol script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- winxy pistol
- crypto
- Python

## Tools

python, pwntools, pycryptodome

## Phases

### analysis: Review the documented script

# return process(['python', 'server.py'])

**Expected:** The script's inputs and assumptions match the target.

### exploitation: winxy pistol

Run the documented winxy pistol script with challenge-specific values.

```python
import hashlib
from pwn import process, remote
from tqdm import tqdm
from Crypto.Util.strxor import strxor

from server import DEATH_CAUSES

PREFIX = b'you continue walking. turn to page '
SUFFIX = b'.'

def decrypt(k, enc):
	key = k.to_bytes(1024//8, 'big')
	pad = hashlib.shake_256(key).digest(len(enc))
	return strxor(pad, enc)

def get_io():
	# return process(['python', 'server.py'])
	return remote('dicec.tf', 31002)

def recvlineafter(io, delim):
	io.recvuntil(delim)
	return io.recvline()

def sneak(c, t):
	while True:
		io = get_io()
		n = int(recvlineafter(io, b'n: '))
		x0 = int(recvlineafter(io, b'x0: '))
		v = (t + x0) % n
		io.sendlineafter(b'v: ', str(v).encode())
		c0 = bytes.fromhex(recvlineafter(io, b'c0: ').decode().strip())
		for cause in DEATH_CAUSES:
			die = f'you die of {cause}.'
			msg = die.encode().ljust(64, b'\x00')
			m = strxor(strxor(msg, c0), c).rstrip(b'\x00')
			if m.startswith(PREFIX) and m.endswith(SUFFIX) and m[len(PREFIX):-len(SUFFIX)].isdigit():
				io.close()
				return int(m[len(PREFIX):-len(SUFFIX)])
		io.close()

io = get_io()

for _ in tqdm(range(64)):
	n = int(recvlineafter(io, b'n: '))
	x0 = int(recvlineafter(io, b'x0: '))
	x1 = int(recvlineafter(io, b'x1: '))
	v = x0
	io.sendlineafter(b'v: ', str(v).encode())
	c0 = bytes.fromhex(recvlineafter(io, b'c0: ').decode().strip())
	c1 = bytes.fromhex(recvlineafter(io, b'c1: ').decode().strip())

	m = decrypt(0, c0).rstrip(b'\x00')
	if m.startswith(PREFIX) and m.endswith(SUFFIX) and m[len(PREFIX):-len(SUFFIX)].isdigit():
		page = int(m[len(PREFIX):-len(SUFFIX)])
	else:
		page = sneak(c1, (v - x1))

	io.sendlineafter(b'turn to page: ', str(page).encode())

io.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `crypto/winxy-pistol/solve.py`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/crypto/winxy-pistol/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
