# engineTest

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D142E848B5188475`
> Repository: pwning/public-writeup
> Original path: 0ctf2017/engineTest/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/engineTest/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 0 CTF 2017
**Difficulty:** 

## Description

engineTest was a VM-keygenme style reversing challenge. The engineTest binary is not strictly a VM interpreter. Rather, it seemed to be a model-finder for a given system of boolean logical equations.

## Concept

engineTest was a VM-keygenme style reversing challenge. The engineTest binary is not strictly a VM interpreter. Rather, it seemed to be a model-finder for a given system of boolean logical equations.

## Objective

Reproduce the documented solution for engineTest and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, gdb, z3

## Phases

### exploitation: Solution

Even though engineTest is not strictly a VM interpreter, it can be solved like one. The second half of the program essentially executes a fixed sequence of boolean And/Or/Xor/Ite instructions (which are generated during the first half of program). Similar to many VMs (or real architectures), each of these instructions takes 2-3 source operands, performs its operation, and then stores the result into a destination operand. In memory, each instruction consists of 5 64-bit integers: the opcode (1 t

```bash
set height unlimited
set width unlimited
b *0x402DD7
commands
x/5gx $rax
continue
end
run
```

**Expected:** shows that for most inputs, a "FAILURE" message gets printed.

### exploitation: Solution (command 2)

Even though engineTest is not strictly a VM interpreter, it can be solved like one. The second half of the program essentially executes a fixed sequence of boolean And/Or/Xor/Ite instructions (which are generated during the first half of program). Similar to many VMs (or real architectures), each of these instructions takes 2-3 source operands, performs its operation, and then stores the result into a destination operand. In memory, each instruction consists of 5 64-bit integers: the opcode (1 t

```python
from z3 import *

trace = eval(open('dump.txt').read())

maxidx = max(max(i) for i in trace)
bits = [Bool('x%d' % i) for i in range(maxidx+1)]
# This models the interpreter loop
for code, x, y, z, w in trace:
  if   code == 1: bits[w] = And(bits[x], bits[y])
  elif code == 2: bits[w] = Or(bits[x], bits[y])
  elif code == 3: bits[w] = Xor(bits[x], bits[y])
  elif code == 4: bits[w] = If(bits[x], bits[y], bits[z])
  else: assert False

S = Solver()
# Bit 34792 controls whether the VM bytecode prints a
# success or failure message.
S.add(bits[34792])
print S.check()

# Print the input that satisfies the constraint (i.e. the flag)
for i in range(2, 0x112, 8):
  x = 0
  for j in range(i, i+8)[::-1]:
    x <<= 1
    x |= int(str(m[Bool('x%d' % j)]) == 'True')
  if x != 0:
    print chr(x)
```

**Expected:** shows that for most inputs, a "FAILURE" message gets printed.

## Source

- Repository: `pwning/public-writeup`
- Path: `0ctf2017/engineTest/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/engineTest/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
