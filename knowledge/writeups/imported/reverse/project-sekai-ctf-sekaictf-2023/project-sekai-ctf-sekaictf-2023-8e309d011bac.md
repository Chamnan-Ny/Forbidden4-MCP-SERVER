# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E31DCDF6D4CE20E`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: reverse/conquest-of-camelot/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/reverse/conquest-of-camelot/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

The challenge is an OCaml binary. OCaml is a functional programming language, and existing decompilers are not very good at decompiling OCaml binaries. However, since the binary is unstripped, a lot of debug info/symbols are present and we can statically analyze the binary to understand what it does. If you run it, it prompts for flag input and sending some stuff it shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.13.1. We could quickly locate where is "Quest Failed!" string in IDA: Scrolling up, we see all functions seem to be present in .data section, e.g. These are loaded in camlDuneexeCamelotentry(). Let's take op1 as an example, With the help of ChatGP

## Concept

The challenge is an OCaml binary. OCaml is a functional programming language, and existing decompilers are not very good at decompiling OCaml binaries. However, since the binary is unstripped, a lot of debug info/symbols are present and we can statically analyze the binary to understand what it does. If you run it, it prompts for flag input and sending some stuff it shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.13.1. We could quickly locate where is "Quest Failed!" string in IDA: Scrolling up, we see all functions seem to be present in .data section, e.g. These are loaded in camlDuneexeCamelotentry(). Let's take op1 as an example, With the help of ChatGP

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binary Analysis
- Binary Analysis (command 2)
- Binary Analysis (command 3)
- Solution

## Tools

file, z3

## Phases

### analysis: Binary Analysis

The challenge is an OCaml binary. OCaml is a functional programming language, and existing decompilers are not very good at decompiling OCaml binaries. However, since the binary is unstripped, a lot of debug info/symbols are present and we can statically analyze the binary to understand what it does. If you run it, it prompts for flag input and sending some stuff it shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.13.1. We could quickly locate where is "Quest F

```bash
file camelot
camelot: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=dabca2daf892efba44b392faff3476f493839743, for GNU/Linux 3.2.0, with debug_info, not stripped
./camelot
   _________
  |o^o^o^o^o|
  {   _!_   }
   \   !   /
    `.   .'
      )=(
     ( + )
      ) (
  .--'   `--.
  `---------'
Enter the riddle, the flag: aaa
Quest Failed!
```

**Expected:** shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.

### analysis: Binary Analysis (command 2)

The challenge is an OCaml binary. OCaml is a functional programming language, and existing decompilers are not very good at decompiling OCaml binaries. However, since the binary is unstripped, a lot of debug info/symbols are present and we can statically analyze the binary to understand what it does. If you run it, it prompts for flag input and sending some stuff it shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.13.1. We could quickly locate where is "Quest F

```c
; #line "/home/sahuang/.opam/4.13.1/.opam-switch/build/ocaml-base-compiler.4.13.1/runtime/main.c" 35
```

**Expected:** shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.

### analysis: Binary Analysis (command 3)

The challenge is an OCaml binary. OCaml is a functional programming language, and existing decompilers are not very good at decompiling OCaml binaries. However, since the binary is unstripped, a lot of debug info/symbols are present and we can statically analyze the binary to understand what it does. If you run it, it prompts for flag input and sending some stuff it shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.13.1. We could quickly locate where is "Quest F

```c
.data:00000000000A7EC8 51 75 65 73 74 20 46 61 69 6C+camlDune__exe__Camelot__37 db 'Quest Failed!',0Ah,0
.data:00000000000A7EC8 65 64 21 0A 00                                                        ; DATA XREF: .data:00000000000A7EA0↑o
.data:00000000000A7EC8                                                                       ; .data:camlDune__exe__Camelot__38↑o
```

**Expected:** shows wrong: Side note: When loading in IDA, we see the OCaml compiler version is 4.

### exploitation: Solution

The challenge now becomes a machine learning model reversing. Obviously, because the models are all sequential, or linear, z3 would come to mind immediately. Since we have 3 layers, we need to z3 on the entire model. Our first step, of course, is to recover the weights and biases in each layer, or getting w1, w2, w3, b1, b2, b3. These were determined by the selected seed and generated from camlDuneexeCamelotgen_213. To achieve this, we wrote a simple generator.ml that prints the fixed random val

```c
.data:00000000000A7CF8 2D 38 38 35 39 2E 36 32 39 37+camlDune__exe__Camelot__40 db '-8859.629708 4668.944314 14964.687140 5221.351238 30128.923381 1191.146013 38029.254538 -29785.'
.data:00000000000A7CF8 30 38 20 34 36 36 38 2E 39 34+                                        ; DATA XREF: camlDune__exe__Camelot__entry+319↑o
.data:00000000000A7CF8 34 33 31 34 20 31 34 39 36 34+db '783891 2038.716977 -41632.198671 -12066.491931 47615.551687 10131.830116 35.085165 -17320.61859'
.data:00000000000A7CF8 2E 36 38 37 31 34 30 20 35 32+db '0 -3345.000640 18766.341022 -43893.638377 -7776.187304 -9402.849560 32075.456052 21748.170142 5'
.data:00000000000A7CF8 32 31 2E 33 35 31 32 33 38 20+db '3843.973570 23277.467223 -15851.303310 11959.461673 30601.322541 42117.380689 -11118.021785',0
```

**Expected:** output file out.

### exploitation: Solution (command 2)

The challenge now becomes a machine learning model reversing. Obviously, because the models are all sequential, or linear, z3 would come to mind immediately. Since we have 3 layers, we need to z3 on the entire model. Our first step, of course, is to recover the weights and biases in each layer, or getting w1, w2, w3, b1, b2, b3. These were determined by the selected seed and generated from camlDuneexeCamelotgen_213. To achieve this, we wrote a simple generator.ml that prints the fixed random val

```py
from z3 import *
from fractions import Fraction

output = "-8859.629708 4668.944314 14964.687140 5221.351238 30128.923381 1191.146013 38029.254538 -29785.783891 2038.716977 -41632.198671 -12066.491931 47615.551687 10131.830116 35.085165 -17320.618590 -3345.000640 18766.341022 -43893.638377 -7776.187304 -9402.849560 32075.456052 21748.170142 53843.973570 23277.467223 -15851.303310 11959.461673 30601.322541 42117.380689 -11118.021785".split(" ")
output = [int(float(i) * 1000000) for i in output]
output = [[Fraction(i, 1000000)] for i in output]

data = open("out.txt", "r").readlines()
w1, b1, w2, b2, w3, b3 = eval(data[0]), eval(data[1]), eval(data[2]), eval(data[3]), eval(data[4]), eval(data[5])

# print shapes
print(f"w1: {len(w1)}x{len(w1[0])}")
print(f"b1: {len(b1)}")
print(f"w2: {len(w2)}x{len(w2[0])}")
print(f"b2: {len(b2)}")
print(f"w3: {len(w3)}x{len(w3[0])}")
print(f"b3: {len(b3)}")

'''
w1: 512x36
b1: 512
w2: 137x512
b2: 137
w3: 29x137
b3: 29
'''

w1 = [[Fraction(round(i*100), 100) for i in j] for j in w1]
b1 = [[Fraction(round(i*100), 100)] for i in b1]
w2 = [[Fraction(round(i*100), 100) for i in j] for j in w2]
b2 = [[Fraction(round(i*100), 100)] for i in b2]
w3 = [[Fraction(round(i*100), 100) for i in j] for j in w3]
b3 = [[Fraction(round(i*100), 100)] for i in b3]
print(b3)
# [[Fraction(-77, 100)], [Fraction(33, 100)], [Fraction(87, 100)], [Fraction(-23, 25)], [Fraction(43, 100)], [Fraction(-19, 100)], [Fraction(-49, 100)], [Fraction(23, 100)], [Fraction(21, 100)], [Fraction(1, 10)], [Fraction(-1, 4)], [Fraction(21, 100)], [Fraction(-8, 25)], [Fraction(81, 100)], [Fraction(-21, 100)], [Fraction(23, 25)], [Fraction(39, 100)], [Fraction(-61, 100)], [Fraction(-89, 100)], [Fraction(-73, 100)], [Fraction(23, 100)], [Fraction(21, 100)], [Fraction(-13, 50)], [Fraction(-3, 5)], [Fraction(19, 25)], [Fraction(-29, 50)], [Fraction(-43, 50)], [Fraction(-19, 100)], [Fraction(31, 50)]]
```

**Expected:** output file out.

### exploitation: Solution (command 3)

The challenge now becomes a machine learning model reversing. Obviously, because the models are all sequential, or linear, z3 would come to mind immediately. Since we have 3 layers, we need to z3 on the entire model. Our first step, of course, is to recover the weights and biases in each layer, or getting w1, w2, w3, b1, b2, b3. These were determined by the selected seed and generated from camlDuneexeCamelotgen_213. To achieve this, we wrote a simple generator.ml that prints the fixed random val

```py
def matmul(a, b):
    m = len(a)
    n = len(a[0])
    p = len(b[0])
    output = []
    for i in range(m):
        curr_row = []
        for j in range(p):
            curr_row.append(Fraction(0, 1))
        output.append(curr_row)
    for i in range(m):
        for j in range(p):
            for k in range(n):
                output[i][j] += a[i][k] * b[k][j]
    return output

def matsum(a, b):
    output = []
    for i in range(len(a)):
        output.append([a[i][0] + b[i][0]])
    return output

def matdiff(a, b):
    output = []
    for i in range(len(a)):
        output.append([a[i][0] - b[i][0]])
    return output

x = [BitVec("x%d" % i, 8) for i in range(36)]
s = Solver()
for i in range(6, 35):
    s.add(x[i] >= 32)
    s.add(x[i] <= 126)

s.add(x[0] == ord("S"))
s.add(x[1] == ord("E"))
s.add(x[2] == ord("K"))
s.add(x[3] == ord("A"))
s.add(x[4] == ord("I"))
s.add(x[5] == ord("{"))
s.add(x[35] == ord("}"))
```

**Expected:** output file out.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `reverse/conquest-of-camelot/solution/README.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/reverse/conquest-of-camelot/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
