# Internetwache CTF 2016 : It's Prime Time!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FEEE46A34727705`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/code/its-prime-time-60/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/its-prime-time-60/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

Same thing as the previous problem; if you stick the input into sympy, it simplifies the task.

## Concept

Same thing as the previous problem; if you stick the input into sympy, it simplifies the task.

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : It's Prime Time! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

Same thing as the previous problem; if you stick the input into sympy, it simplifies the task.

```python
import socket
from sympy import nextprime

s = socket.socket()
s.connect(("{target_ip}", 11059))
print s.recv(1024)

while True:
	problem = s.recv(1024)
	print problem
	N = int(problem.split("Find the next prime number after ")[1].strip(":\n"))
	sol = nextprime(N)
	s.send("%s\n" % sol)
	print s.recv(19)
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/code/its-prime-time-60/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/code/its-prime-time-60/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
