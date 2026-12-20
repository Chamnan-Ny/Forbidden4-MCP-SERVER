# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F10CDC55DA619DC`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/HackUCF/scripting/Homework/solver.py
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/HackUCF/scripting/Homework/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

!/bin/python3 # print(eq, "=", int(eval(eq)))

## Concept

!/bin/python3 # print(eq, "=", int(eval(eq)))

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/bin/python3 # print(eq, "=", int(eval(eq)))

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
#!/bin/python3
from pwn import *

r = remote("ctf.hackucf.org", 10104)

r.recvuntil('return!')
while(True):
	try:
		l = r.recv().lstrip()
		print(l)
		if b"=" in l:
			eq = l[:-3]
			eq = eq.replace(b"/", b"//")
			# print(eq, "=", int(eval(eq)))
			r.sendline(str(int(eval(eq))))
			r.sendline("\n")
	except:
		exit()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/HackUCF/scripting/Homework/solver.py`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/HackUCF/scripting/Homework/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
