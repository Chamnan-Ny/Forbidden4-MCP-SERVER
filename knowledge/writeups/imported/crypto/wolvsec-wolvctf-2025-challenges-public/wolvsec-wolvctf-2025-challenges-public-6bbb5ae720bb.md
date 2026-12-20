# crack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC86B95F2ED31025`
> Repository: WolvSec/WolvCTF-2025-Challenges-Public
> Original path: crypto/ShiftHappens/solve/crack.py
> Source: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/crypto/ShiftHappens/solve/crack.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** WolvCTF 2025 Challenges Public
**Difficulty:** 

## Description

!/usr/bin/sage -python length of known ciphertext plaintext must be 2l bits, where l is the length of the key bits obtained by bitwise XORing the known plaintext with the ciphertext obetained from gen_keybits file create the U matrix generate inverse of U generate V matrix

## Concept

!/usr/bin/sage -python length of known ciphertext plaintext must be 2l bits, where l is the length of the key bits obtained by bitwise XORing the known plaintext with the ciphertext obetained from gen_keybits file create the U matrix generate inverse of U generate V matrix

## Objective

Use the documented crack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crack
- crypto
- Python

## Tools

python, file, sage

## Phases

### analysis: Review the documented script

!/usr/bin/sage -python length of known ciphertext plaintext must be 2l bits, where l is the length of the key bits obtained by bitwise XORing the known plaintext with the ciphertext obetained from gen_keybits file create the U matrix generate inverse of U generate V matrix

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crack

Run the documented crack script with challenge-specific values.

```python
#!/usr/bin/sage -python

from sage.all import *

# length of known ciphertext
l = 16
# plaintext must be 2l bits, where l is the length of the 
# key bits obtained by bitwise XORing the known plaintext with the ciphertext

#obetained from gen_keybits file
kbits = [0,0,0,0,1,1,0,0,1,0,1,0,0,1,1,0,1,1,0,0,1,1,1,1,1,1,0,1,0,0,1,0] # this is the initial state

# create the U matrix
ulist = []
for i in range(l):
    state = kbits[i:l+i]
    ulist.append(state)

U = matrix(GF(2), ulist)
print(f"Determinant of U: {det(U)}")

# generate inverse of U
W = U.inverse()

# generate V matrix
vlist = []
for i in range(1,l+1):
    state = kbits[i:l+i]
    vlist.append(state)

V = matrix(GF(2), vlist)

#Generate S matrix
S = V*W
print(S[-1])
# last row of s is the FEEDBACK

# now I know the initial state and also I know the feedback
state = 0b0000110010100110  #1100111111010010 next 
print("init State: ",state)
feedback = 0
for i in range(16):
    feedback += int(S[-1][i])*(2**(15-i))
print("Feedback: ",bin(feedback))

# generate the bitstream for the XOR
def next(current_state,feedback):
    bit = 0
    for i in range(16):
        bit = bit ^ ( ((current_state >> i) & 1) & ((feedback >> i) & 1 ) )
    new_state = (current_state > 15) & 1;
    bitstream.append(bit)
    state = next(state,feedback)

# now that the bitstream has been generated
# we can xor the ciphertext with the bitstream
f = open("ciphertext.txt","r")
lines = f.readlines()
for i in range(60):
    line = lines[i]
    num = int(line,2)
    new = []
    for j in range(8):
        to_print = (num >> (7-j)) & 1
        to_print = to_print ^ bitstream[i*8 + j]
        new.append(to_print)
    print(chr(int(''.join(map(str, new)),2)),end='')
print()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2025-Challenges-Public`
- Path: `crypto/ShiftHappens/solve/crack.py`
- Commit: `3dcf56bfae15d1f8abc73174dbcade8e4ad0361b`
- URL: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/crypto/ShiftHappens/solve/crack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
