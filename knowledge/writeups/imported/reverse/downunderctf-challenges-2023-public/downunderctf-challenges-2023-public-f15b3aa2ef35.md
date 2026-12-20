# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19301885C644EFCB`
> Repository: downunderctf/Challenges_2023_Public
> Original path: rev/wrong-signal/solve/solver.py
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/wrong-signal/solve/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

#################### s    #            e# #### ######## ###### #         # ######## #### ###### #        # ###### ########## ## #      #   # ######### ### ### # #     # ####################

## Concept

#################### s    #            e# #### ######## ###### #         # ######## #### ###### #        # ###### ########## ## #      #   # ######### ### ### # #     # ####################

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

#################### s    #            e# #### ######## ###### #         # ######## #### ###### #        # ###### ########## ## #      #   # ######### ### ### # #     # ####################

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import sys

maze = """
#####################
#s    #            e#
##### ######## ######
#         #         #
######### #### ######
#          #        #
####### ########## ##
#        #      #   #
# ######### ### ### #
#             #     #
#####################
""".replace('\n','')

seen_pos = set()
soln = []
stack = [(maze.index('s'), [])]
while stack:
	pos, sofar = stack.pop(0)
	if pos in seen_pos:
		continue
	if maze[pos] == 'e':
		soln = sofar
		break
	for d in [-21, -1, 1, 21]:
		if 0 <= pos + d < len(maze) and maze[pos + d] != '#':
			stack.append((pos + d, sofar + [[-21, -1, 1, 21].index(d)]))
	seen_pos |= {pos}

print(soln, file=sys.stderr)

output = []
mangle_buf = [0xc2, 0xea, 0x96, 0xb6, 0xc, 0x9c, 0x92, 0xe5, 0x72, 0xff, 0xe9, 0x3d, 0x11, 0x54, 0xc1, 0x9f]
for b in range(16):
	o = 0
	for i in range(4):
		o |= soln[b * 4 + i] << (i * 2)
	output.append(o ^ mangle_buf[b])

"""
target = b'hElCYi8OxUF7PAA5'
for a, b in zip(output, target):
	print(hex(a ^ b), end=', ')
"""

print(bytes(output).decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `rev/wrong-signal/solve/solver.py`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/wrong-signal/solve/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
