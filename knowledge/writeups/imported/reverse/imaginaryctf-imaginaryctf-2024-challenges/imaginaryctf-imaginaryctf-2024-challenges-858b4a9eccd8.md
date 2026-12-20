# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B98BB71B4AB690E`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Reversing/bf/challenge/solve.py
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/bf/challenge/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

Example Let's go through this: "," takes one byte input. ">>" Moves to the 2nd cell [0] -> [1] -> [2] The next part is basic multiplcation. It writes "x" (this case 5) in the current cell (2nd) It then moves left (1st cell) then add "y" (in this case 7), to the 1st cell it moves right to the second cell, then subtract 1. Note the `[]` indicate for loop. It stops when the current cell has a value of 0 Detailed example: Input is "i". It looks like: [105,0,0] Move to cell and add "x": [105,0,5] ^ (Current cell) Move left, Add "y", the move right, subtract one: [105,7,4] Repeat: [105,14,3] Repeat:

## Concept

Example Let's go through this: "," takes one byte input. ">>" Moves to the 2nd cell [0] -> [1] -> [2] The next part is basic multiplcation. It writes "x" (this case 5) in the current cell (2nd) It then moves left (1st cell) then add "y" (in this case 7), to the 1st cell it moves right to the second cell, then subtract 1. Note the `[]` indicate for loop. It stops when the current cell has a value of 0 Detailed example: Input is "i". It looks like: [105,0,0] Move to cell and add "x": [105,0,5] ^ (Current cell) Move left, Add "y", the move right, subtract one: [105,7,4] Repeat: [105,14,3] Repeat:

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- reverse_engineering

## Phases

### analysis: Review the documented script

Example Let's go through this: "," takes one byte input. ">>" Moves to the 2nd cell [0] -> [1] -> [2] The next part is basic multiplcation. It writes "x" (this case 5) in the current cell (2nd) It then moves left (1st cell) then add "y" (in this case 7), to the 1st cell it moves right to the second cell, then subtract 1. Note the `[]` indicate for loop. It stops when the current cell has a value of 0 Detailed example: Input is "i". It looks like: [105,0,0] Move to cell and add "x": [105,0,5] ^ (Current cell) Move left, Add "y", the move right, subtract one: [105,7,4] Repeat: [105,14,3] Repeat:

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
f = open('bf.txt').read()

# Example

x=5
y=7
z=140

format_bf = f",>>{'+'*x}[-]]>" Moves to the 2nd cell [0] -> [1] -> [2]
# The next part is basic multiplcation. It writes "x" (this case 5) in the current cell (2nd)
# It then moves left (1st cell) then add "y" (in this case 7), to the 1st cell
# it moves right to the second cell, then subtract 1. Note the `[]` indicate for loop. It stops when the current cell has a value of 0

# Detailed example:

# Input is "i". It looks like:

# [105,0,0]
# Move to cell and add "x":
# [105,0,5]
# 	     ^ (Current cell)

# Move left, Add "y", the move right, subtract one:
# [105,7,4]
# Repeat:
# [105,14,3]
# Repeat:
# [105,21,2]
# Repeat:
# [105,28,1]
# Repeat:
# [105,35,0]
#         ^ (Current cell value 0, breaks out of loop)

# As you can see, we did 7*5 = 35 :)

# "]>')
f=''.join(f)
f=f.replace(">-]]>')
f=''.join(f)
f=f.split(">]]<")

x_array=[]
y_array=[]
for i in f:
	x_count=0
	y_count=0
	x=True
	for j in i:
		if j == '+':
			if x:
				x_count+=1
			else:
				y_count+=1
		if j == '[':
			x = False
			continue
		if j == '<':
			continue 
	if x_count != 0:
		x_array.append(x_count)
	if y_count != 0:
		y_array.append(y_count)

# Found x,y, and z!

flag=[]
# f + (x*y) - z = 0
# f + (x*y) = z
# f = z - (x*y)
for i in range(len(x_array)):
	x=x_array[i]
	y=y_array[i]
	z=z_array[i]
	flag.append(chr(z-(x*y)))

print(''.join(flag)) # Got our flag!
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Reversing/bf/challenge/solve.py`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/bf/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
