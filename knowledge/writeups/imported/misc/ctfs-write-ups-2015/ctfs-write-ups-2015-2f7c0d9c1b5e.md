# OpenToAll CTF 2015: Math Is Hard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3F94C7194335F89`
> Repository: ctfs/write-ups-2015
> Original path: opentoall-ctf-2015/misc/math-is-hard/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/misc/math-is-hard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Opentoall CTF 2015
**Difficulty:** 

## Description

by c0riolis This challenge was in 3 steps: Compute a sum Solve an equation Compute the value of the derivated of the given function at a specific point Each of these steps had to be done 8 times. Let's begin by making a function for the first step. Since it's always a sum between 2 numbers, we can just extract the two numbers and naively compute the sum. For the second step we'll just use a module: numpy which already implement linear equation solving. for two equations: a*x + b*y = c a'*x' + b'*y' = c' With a, a', b, b', c, c' constants and x, y undefined values, we can use numpy to get the solution tuple (x, y) like this: Applying it to our case: Finally, the third part which seems to be t

## Concept

by c0riolis This challenge was in 3 steps: Compute a sum Solve an equation Compute the value of the derivated of the given function at a specific point Each of these steps had to be done 8 times. Let's begin by making a function for the first step. Since it's always a sum between 2 numbers, we can just extract the two numbers and naively compute the sum. For the second step we'll just use a module: numpy which already implement linear equation solving. for two equations: a*x + b*y = c a'*x' + b'*y' = c' With a, a', b, b', c, c' constants and x, y undefined values, we can use numpy to get the solution tuple (x, y) like this: Applying it to our case: Finally, the third part which seems to be t

## Objective

Reproduce the documented solution for OpenToAll CTF 2015: Math Is Hard and recover the flag.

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

by c0riolis This challenge was in 3 steps: Compute a sum Solve an equation Compute the value of the derivated of the given function at a specific point Each of these steps had to be done 8 times. Let's begin by making a function for the first step. Since it's always a sum between 2 numbers, we can just extract the two numbers and naively compute the sum. For the second step we'll just use a module: numpy which already implement linear equation solving. for two equations: a*x + b*y = c a'*x' + b'

```python
def calc(s):
    data = s.recv(4096).decode().split()[-3:] # Extract the calc datas
    nb1 = int(data[0])
    nb2 = int(data[2])
    res = str(nb1 + nb2)
    s.send(res.encode())
```

### analysis: Write-up (command 2)

by c0riolis This challenge was in 3 steps: Compute a sum Solve an equation Compute the value of the derivated of the given function at a specific point Each of these steps had to be done 8 times. Let's begin by making a function for the first step. Since it's always a sum between 2 numbers, we can just extract the two numbers and naively compute the sum. For the second step we'll just use a module: numpy which already implement linear equation solving. for two equations: a*x + b*y = c a'*x' + b'

```python
import numpy

A = numpy.array([[a, b], [a', b']])
B = numpy.array([c], [c'])
r = numpy.linalg.solve(A, B)
```

### analysis: Write-up (command 3)

by c0riolis This challenge was in 3 steps: Compute a sum Solve an equation Compute the value of the derivated of the given function at a specific point Each of these steps had to be done 8 times. Let's begin by making a function for the first step. Since it's always a sum between 2 numbers, we can just extract the two numbers and naively compute the sum. For the second step we'll just use a module: numpy which already implement linear equation solving. for two equations: a*x + b*y = c a'*x' + b'

```python
def equation(s):
    data = s.recv(4096).decode()
    # Extract the equations
    eq1, eq2 = tuple(data.split('\n')[-4:-2])
    eq1, eq2 = eq1.split(), eq2.split()
    # Extract equations members
    eq1x, eq1y, eq1z = int(eq1[0][:-1]), int(eq1[2][:-1]), int(eq1[4])
    eq2x, eq2y, eq2z = int(eq2[0][:-1]), int(eq2[2][:-1]), int(eq2[4])
    # Solve with numpy
    a = numpy.array([[eq1x, eq1y], [eq2x, eq2y]])
    b = numpy.array([[eq1z], [eq2z]])
    res = numpy.linalg.solve(a, b)
    x = str(res[0])[1:-2]
    y = str(res[1])[1:-2]
    s.send(x.encode())
    s.send(y.encode())
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `opentoall-ctf-2015/misc/math-is-hard/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/misc/math-is-hard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
