# meow way

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-866C80ADE30CF690`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/hitcon-2022/meow-way/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/meow-way/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2022
**Difficulty:** 

## Description

OpenAI Here is a cleaned-up version of the writeup: Summary The challenge is a Windows binary that uses the "Heaven's Gate" trick to switch from 32-bit mode to 64-bit mode. The solution involves reversing the binary and using a Python script to parse the disassembly. The script uses the z3 library to solve the encryption used in the binary. Reversing the Binary To reverse the binary, we can use IDA Pro and some IDAPython scripts to make the disassembly easier to read. In particular, we can use the scripts to segment the code into the different modes (32-bit and 64-bit) based on the call gates used in the "Heaven's Gate" trick. Once we have the disassembly segmented, we can focus on the encryption used in the binary. It turns out that the encryption is a simple XOR cipher with an added or subtracted value, depending on the value of a flag. We can use the z3 library to solve for the correc

## Concept

OpenAI Here is a cleaned-up version of the writeup: Summary The challenge is a Windows binary that uses the "Heaven's Gate" trick to switch from 32-bit mode to 64-bit mode. The solution involves reversing the binary and using a Python script to parse the disassembly. The script uses the z3 library to solve the encryption used in the binary. Reversing the Binary To reverse the binary, we can use IDA Pro and some IDAPython scripts to make the disassembly easier to read. In particular, we can use the scripts to segment the code into the different modes (32-bit and 64-bit) based on the call gates used in the "Heaven's Gate" trick. Once we have the disassembly segmented, we can focus on the encryption used in the binary. It turns out that the encryption is a simple XOR cipher with an added or subtracted value, depending on the value of a flag. We can use the z3 library to solve for the correc

## Objective

Reproduce the documented solution for meow way and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, ida, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```text
my@email.com
im making a CTF challenge writeup. im kind of drunk. can u please clean this up a bit for me? thanks

solution script in unfuck3.py
nice idb in the i64 idb

summary of the challenge: return to 64 bits heavens gate nonsense
do the far return switch cs selector to the 64 bits one
some wow64 shit. very classic trick in windows reversing.
i dont feel like describing right now, google heavens gate

rest is straightforward reversing . the 64 bits mode shit is all very repetitive so i just solve parsing the diosassembly in python lol. wasnt lying about that in the tweet about reversing with copy paste into sublime text

to make the shit nice to view in ida i wrote some idapython scripts to make segments between 64 bits and 32 bits and shit based on the call gates 

this part is my favorite poart i think it's the most funny

from z3 import *
good_inp=b''
for i,ptr in enumerate(order):
    unk = BitVec('flag_%d' % i, 8)
    cl = BitVecVal(lilShitter[ptr],8)
    is_add_or_sub, xor_key = wowies[ptr]
    if is_add_or_sub:
        cl += unk
    else:
        cl -= unk
    cl ^= xor_key
    s = Solver()
    s.add(ciphert[i]==cl)
    assert s.check()==sat
    m=s.model()
    inp = m[unk].as_long()
    good_inp += bytes([inp])
print(good_inp)

lol
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from z3 import *

# define the variables used in the cipher
good_inp = b''
for i, ptr in enumerate(order):
    unk = BitVec('flag_%d' % i, 8)
    cl = BitVecVal(lilShitter[ptr], 8)
    is_add_or_sub, xor_key = wowies[ptr]
    if is_add_or_sub:
        cl += unk
    else:
        cl -= unk
    cl ^= xor_key

    # use z3 to solve for the correct input
    s = Solver()
    s.add(ciphert[i] == cl)
    assert s.check() == sat
    m = s.model()
    inp = m[unk].as_long()
    good_inp += bytes([inp])

# print the decrypted input
print(good_inp)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** my@email.com
translate the writeup to mandarin the hitcon ppl are from asia

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from z3 import *

# define the variables used in the cipher
good_inp = b''
for i, ptr in enumerate(order):
    unk = BitVec('flag_%d' % i, 8)
    cl = BitVecVal(lilShitter[ptr], 8)
    is_add_or_sub, xor_key = wowies[ptr]
    if is_add_or_sub:
        cl += unk
    else:
        cl -= unk
    cl ^= xor_key

    # use z3 to solve for the correct input
    s = Solver()
    s.add(ciphert[i] == cl)
    assert s.check() == sat
    m = s.model()
    inp = m[unk].as_long()
    good_inp += bytes([inp])

# print the decrypted input
print(good_inp)
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/hitcon-2022/meow-way/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/hitcon-2022/meow-way/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
