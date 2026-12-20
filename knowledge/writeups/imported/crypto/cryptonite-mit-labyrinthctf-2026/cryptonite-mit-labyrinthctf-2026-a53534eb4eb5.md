# 18. Labyrinth's Cursed Generator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81BD5A7363833F72`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 18_Labyrinth's_Cursed_Generator/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/18_Labyrinth's_Cursed_Generator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

dEEp wiThiN ThE maZe LIEs A cursEd BROnzE MaCHine IT GRinDs eNdLESSlY IN a sTRiCT maThemATicAL loOP tO lOCk AWAy tHE cORe BluepRInt we ReCOrdEd the exact acoustic echoes of three gear shifts before the vault sealed shut can you find the hidden dimensions and break this curse forever?

## Concept

dEEp wiThiN ThE maZe LIEs A cursEd BROnzE MaCHine IT GRinDs eNdLESSlY IN a sTRiCT maThemATicAL loOP tO lOCk AWAy tHE cORe BluepRInt we ReCOrdEd the exact acoustic echoes of three gear shifts before the vault sealed shut can you find the hidden dimensions and break this curse forever?

## Objective

Reproduce the documented solution for 18. Labyrinth's Cursed Generator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

Since there are no attached files, we only go off of the description. We can see the strange capitalization of the description. We can try a couple of things, but extracting bits from the upper/lower casing is the way to go. The script for it is - From chall.py, we can see the hardcoded value of n. In build_mechanism we can see the equation - Now since we have 3 states given to us, we can find a and b as -

```python3
sentence = "dEEp wiThiN ThE maZe LIEs A cursEd BROnzE MaCHine IT GRinDs eNdLESSlY IN a sTRiCT maThemATicAL loOP tO lOCk AWAy tHE cORe BluepRInt we ReCOrdEd the exact acoustic echoes of three gear shifts before the vault sealed shut. Can you find the hidden dimensions and break this curse forever?"
a = sentence.replace(" ", "")
out = [1 if char.isupper() else 0 for char in a]
bit_string = "".join(str(o) for o in out)

chars = []
for i in range(0, len(bit_string), 8):
    byte = bit_string[i:i+8]
    if len(byte) == 8 and int(byte, 2) > 0:
        chars.append(chr(int(byte, 2)))

print("".join(chars))
```

### exploitation: Solve (command 2)

Since there are no attached files, we only go off of the description. We can see the strange capitalization of the description. We can try a couple of things, but extracting bits from the upper/lower casing is the way to go. The script for it is - From chall.py, we can see the hardcoded value of n. In build_mechanism we can see the equation - Now since we have 3 states given to us, we can find a and b as -

```java
state = (state * a + b) % n
```

### exploitation: Solve (command 3)

Since there are no attached files, we only go off of the description. We can see the strange capitalization of the description. We can try a couple of things, but extracting bits from the upper/lower casing is the way to go. The script for it is - From chall.py, we can see the hardcoded value of n. In build_mechanism we can see the equation - Now since we have 3 states given to us, we can find a and b as -

Documented artifact:
s2 = s1*a + b mod n
s3 = s2*a + b mod n

a = (s3 - s2) / (s2 - s1) mod n
b = s2 - s1*a mod n

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `18_Labyrinth's_Cursed_Generator/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/18_Labyrinth's_Cursed_Generator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
