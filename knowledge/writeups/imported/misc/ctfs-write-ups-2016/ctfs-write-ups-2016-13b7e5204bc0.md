# Internetwache CTF 2016 : A numbers game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-378EF79070194073`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/code/a-numbers-game-50/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/a-numbers-game-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

This problem is made trivial with sympy. Using socket to connect to the server, we simply read the equation, stick it into sympy, and then reply. Flag is <REDACTED_FLAG> (not that it really matters now)

## Concept

This problem is made trivial with sympy. Using socket to connect to the server, we simply read the equation, stick it into sympy, and then reply. Flag is <REDACTED_FLAG> (not that it really matters now)

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : A numbers game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

This problem is made trivial with sympy. Using socket to connect to the server, we simply read the equation, stick it into sympy, and then reply. Flag is <REDACTED_FLAG> (not that it really matters now)

```python
import socket
from sympy import *

x = symbols("x")

s = socket.socket()
s.connect(("{target_ip}", 11027))
print s.recv(1024)

while True:
	eq = s.recv(40)
	print "eq: %s" % eq
	lvl = eq.split(".: ")[0]
	eq = eq.split(".: ")[1].split(" = ")
	sol = eval("solve(Eq(%s, %s), x)" % (eq[0], eq[1]))[0]
	s.send("%s\n" % sol)

	print s.recv(19)
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/code/a-numbers-game-50/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/a-numbers-game-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
