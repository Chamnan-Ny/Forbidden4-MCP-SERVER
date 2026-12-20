# Lost Modulus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AADC60D7BC40043`
> Repository: pwning/public-writeup
> Original path: hitcon2018/lost_modulus/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/lost_modulus/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

Crypto I lost my modulus. Can you find it for me? crypto-33dee9470e5b5639777f7c50e4c650e3.py

## Concept

Crypto I lost my modulus. Can you find it for me? crypto-33dee9470e5b5639777f7c50e4c650e3.py

## Objective

Reproduce the documented solution for Lost Modulus and recover the flag.

## Prerequisites

- This part simply imports all important libraries, and sets up two extremely useful helper functions cmdA and cmdB that can be used to quickly perform queries. It also sets up a global running counter of number of queries used (which during the CTF, we called "commands run"). This made it easy for us to diagnose how things are going while it is running.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Query Setup
- Stage 0
- Stage 1
- Stage 2

## Tools

netcat, pwntools, pycryptodome

## Phases

### analysis: Query Setup

This part simply imports all important libraries, and sets up two extremely useful helper functions cmdA and cmdB that can be used to quickly perform queries. It also sets up a global running counter of number of queries used (which during the CTF, we called "commands run"). This made it easy for us to diagnose how things are going while it is running.

```text
from pwn import *
from Crypto.Util.number import *
from gmpy import *
from os import getenv
from random import random

commands_run = 0
commands_run_prog = log.progress("Commands run")

def cmd(c, inp):
	global commands_run
	commands_run += 1
	commands_run_prog.status(str(commands_run))
	conn.recvuntil("cmd: ")
	conn.sendline(c)
	conn.recvuntil("input: ")
	conn.sendline(long_to_bytes(inp).encode('hex'))
	return bytes_to_long(conn.recvline().strip().decode('hex'))
```

### analysis: Stage 0

Here, we set up the connection to the server, and get the encrypted flag flag_enc.

```text
def stage0():
	global conn, flag_enc
	if getenv('LOCAL') != "TRUE":
		conn = remote('{target_ip}', 21701)
	else:
		conn = process('./crypto-33dee9470e5b5639777f7c50e4c650e3.py')
	conn.recvline()
	flag_enc = conn.recvline().strip()
	flag_enc = bytes_to_long(flag_enc.decode('hex'))
	log.success("Stage 0: Complete")
```

### analysis: Stage 1

Now, we have to prime up the encode function by pre-fetching the requisite data. We additionally set up a separate encode function which uses the pre-fetched memo, in order to reduce the number of queries required. It also performs cmdA with 10% probability, to speed up encryptions as mentioned above.

```text
memo = {}

def stage1():
	global memo
	prog = log.progress("Stage 1")
	for i in xrange(1024):
		prog.status(str(i))
		if i % 2 == 0:
			val = cmdA(2 ** i)
		else:
			prev = memo[2 ** (i - 1)]
			val = prev * prev
		memo[2 ** i] = val
	prog.success("Complete")

def encode(inp):
	global memo
	if random() < 0.1:
		memo[inp] = cmdA(inp)
		return memo[inp]
	val = None
	inp_copy = inp
	for k in sorted(memo.keys())[::-1]:
		while k <= inp:
			if val is None:
				val = 1
			val *= memo[k]
			inp -= k
	memo[inp_copy] = val
	assert inp == 0, repr(inp)
	return val
```

### analysis: Stage 2

Now, we move on to actually computing the value of n. This is a relatively standard binary search, with minor modifications to ensure that we are only looking at odd numbers.

```text
def stage2():
	global n
	checks = 0
	low = 0
	high = 2**1023
	prog = log.progress("Stage 2")
	while low <= high:
		mid = (low + high) // 2
		checks += 1
		prog.status("low = %s, high = %s" %
					(hex(low), hex(high)))
		test = mid * 2 + 1
		y = cmdB(encode(test))
		x = test % 256
		if x != y:
			high = mid - 1
		elif x == y:
			low = mid + 1
		else:
			assert False
	prog.success("Complete")
	n = low * 2 + 1
```

### analysis: Stage 3

Now that we have n, we have to compute the flag.

```text
def stage3():
	global flag
	shifter = invert(256, n * n)
	known_flag = []
	prog = log.progress("Stage 3")
	for lsh in xrange(128):
		assert lsh == len(known_flag)
		val = flag_enc
		prev_lsh = lsh - 1
		subtr_val = 0
		while prev_lsh >= 0:
			prev = known_flag[prev_lsh]
			subtr_val *= 256
			subtr_val += prev
			prev_lsh -= 1
		if lsh > 0:
			neg = ((n * n) - subtr_val) % (n * n)
			val = val * cmdA(neg)
		test = pow(val, shifter ** lsh, n * n)
		known_flag.append(cmdB(test))
		if known_flag[-1] == 0:
			break
		prog.status(repr(''.join(map(chr, known_flag))[::-1]))
	flag = ''.join(map(chr, known_flag))[::-1].strip('\0')
	prog.success("Complete")
```

### analysis: Profit

We call out all the stages in order, and profit with a flag!

Documented artifact:
stage0()
stage1()
stage2()
stage3()
log.success("FLAGE!!! " + repr(flag))

### flag_recovery: Flag

~ f0xtr0t (Jay Bosamiya)

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/lost_modulus/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/lost_modulus/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
