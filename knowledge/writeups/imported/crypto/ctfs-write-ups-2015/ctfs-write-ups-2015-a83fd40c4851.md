# ASIS Quals CTF 2015: Simple Algorithm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07F301B272829D5F`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/crypto/simple-algorithm/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/crypto/simple-algorithm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by DerBaer0 We are given a long integer 2712733801194381163880124319146586498182192151917719248224681364019142438188097307292437016388011943193619457377217328473027324319178428 and a python code that converts a flag into an integer. Code My complete code can be found in simple_python.py Sidenote: I don't need this, but who is interested: FAN(n, m) interprets the binary representation of n as string of base m and returns the corresponding value with base 10. Example: The encryption algorith in Pseudocode is Idea The idea is to reverse the algorithm. Therefor we will: Split the integer Find corresponding x concatenate the integer (base 10) convert it to hex end decode the flag To find the x, I

## Concept

by DerBaer0 We are given a long integer 2712733801194381163880124319146586498182192151917719248224681364019142438188097307292437016388011943193619457377217328473027324319178428 and a python code that converts a flag into an integer. Code My complete code can be found in simple_python.py Sidenote: I don't need this, but who is interested: FAN(n, m) interprets the binary representation of n as string of base m and returns the corresponding value with base 10. Example: The encryption algorith in Pseudocode is Idea The idea is to reverse the algorithm. Therefor we will: Split the integer Find corresponding x concatenate the integer (base 10) convert it to hex end decode the flag To find the x, I

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Simple Algorithm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by DerBaer0 We are given a long integer 2712733801194381163880124319146586498182192151917719248224681364019142438188097307292437016388011943193619457377217328473027324319178428 and a python code that converts a flag into an integer. Code My complete code can be found in simple_python.py Sidenote: I don't need this, but who is interested: FAN(n, m) interprets the binary representation of n as string of base m and returns the corresponding value with base 10. Example: The encryption algorith in Ps

Documented artifact:
n = 6
m = 3
6 in binary is 101
FAN(6, 3) = 1 * 3^2 + 0 * 3^1 + 1 * 3^0 = 10

**Expected:** returns the corresponding value with base 10.

### analysis: Write-up (command 2)

by DerBaer0 We are given a long integer 2712733801194381163880124319146586498182192151917719248224681364019142438188097307292437016388011943193619457377217328473027324319178428 and a python code that converts a flag into an integer. Code My complete code can be found in simple_python.py Sidenote: I don't need this, but who is interested: FAN(n, m) interprets the binary representation of n as string of base m and returns the corresponding value with base 10. Example: The encryption algorith in Ps

Documented artifact:
Enc(flag):
encode flag as hex
convert large hex number to base 10
split it in parts of 2 digits
calculate for every part x the value FAN(x, 3) 
concatenate the values

**Expected:** returns the corresponding value with base 10.

### analysis: Write-up (command 3)

by DerBaer0 We are given a long integer 2712733801194381163880124319146586498182192151917719248224681364019142438188097307292437016388011943193619457377217328473027324319178428 and a python code that converts a flag into an integer. Code My complete code can be found in simple_python.py Sidenote: I don't need this, but who is interested: FAN(n, m) interprets the binary representation of n as string of base m and returns the corresponding value with base 10. Example: The encryption algorith in Ps

```python
arr = [FAN(i, 3) for i in range(100)]
for pos in range(len(str(s)) - 1, -1, -1):
    # [...] excluded some special cases
	for val in range(0, 100):
		if str(s)[pos:pos + len(str(arr[val]))] == str(arr[val]):
			possible[pos] += ['%02d|' % val + k for k in possible[pos + len(str(arr[val]))]]
```

**Expected:** returns the corresponding value with base 10.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/crypto/simple-algorithm/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/crypto/simple-algorithm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
