# re160 hello joe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A276DBC2DAB07EB`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/re160-hello-joe/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re160-hello-joe/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

We get a 64 bit binary and some weird text about Mario that doesn't make sense. Popping things open in IDA, we notice a few odd subroutines which are kept as memory and then copied and jumped to later. The addresses are 0x6010c5, 0x601625, 0x601b05, 0x602060, 0x6025c5, and 0x602ac5; we call these set1, set2, set3, set4, set5, and set6, respectively.

## Concept

We get a 64 bit binary and some weird text about Mario that doesn't make sense. Popping things open in IDA, we notice a few odd subroutines which are kept as memory and then copied and jumped to later. The addresses are 0x6010c5, 0x601625, 0x601b05, 0x602060, 0x6025c5, and 0x602ac5; we call these set1, set2, set3, set4, set5, and set6, respectively.

## Objective

Reproduce the documented solution for re160 hello joe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, z3

## Phases

### exploitation: Solution

We notice the binary runs a bit slow, and has these weird rdtsc things scattered about which delay a bit. The first thing we try is to replace those loops with effectively nops, and then use instruction counting. Sadly, this stops working after recovering the prefix 9447{. Looking a bit more closely, it seems that each of the functions we label set1-set6 define some possible allowed sets of values for some of the input bytes. Set6 just checks the obvious things, that the flag starts with 9447{ a

```text
from z3 import *

a = BitVecs(' '.join("a_%d"%i for i in xrange(38)), 4)
s = Solver()

def orr(index, vals):
  return Or(a[index] == vals[0], Or(a[index] == vals[1], a[index] == vals[2]))

for setn in xrange(1,6):
  set5 = open('set%d'%setn).read().split("\n")
  set5_vars = [x.split()[0] for x in set5 if '_BYTE' in x]

  #all but the last..
  for i, var in enumerate(set5_vars[:-1]):
    check = [filter(lambda y:y.startswith('0x'), x.split()) for x in set5 if (('==' in x) and ((var+" ") in x))]
    if check:
      vals = [int(chr(int(x,0)),16) for x in check[0]]
      print setn, i, vals
      s.add(orr(i, vals))

s.check()
print "9447{"+''.join(["%x"%s.model()[v].as_long() for v in a[5:-1]])+"}"
```

**Expected:** output in files named set1-set5.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/re160-hello-joe/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re160-hello-joe/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
