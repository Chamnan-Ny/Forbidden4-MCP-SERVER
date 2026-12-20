# Steroid Stream

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D456F187DD2E05C9`
> Repository: apoirrier/CTFs-writeups
> Original path: PBCTF2021/Crypto/SteroidStream.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Crypto/SteroidStream.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** PBCTF 2021
**Difficulty:** 

## Description

This challenge is similar to Alkaloid Stream except that the fake values are computed differently. To summarize, given the flag having ln bits, the challenge creates a keystream as follows: generate ln independent integers of ln bits denoted key[i]. for i <= ln // 3, compute fake[i] as the XOR of ln//3 different keys randomly chosen in the set [i+1, ln//3-1]. generate a random keystream of size ln and define public[i] = (fake[i], key[i]) if keystream[i] else (key[i], fake[i]). choose a permutation pi and output the keystream pi(keystream) and public data pi(public).

## Concept

Reproduce the documented solution for Steroid Stream and recover the flag.

## Objective

Reproduce the documented solution for Steroid Stream and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Detect if a value is a linear combination of others
- Detect if a value is a linear combination of others (command 2)
- Full exploit

## Tools

python, strings, file

## Phases

### analysis: Detect if a value is a linear combination of others

Let known_keys be a set of keys known and let k be its cardinal. To detect if a value v is a linear combination of elements of known_keys, I put them all in a GF(2) matrix where the rows are the keys and last row is the element. If I don't put v in the matrix, I have a matrix of size k * ln with k independent rows. Therefore the matrix rank is k. If I now add the value as the (k+1)-th row, if it is a linear combination of the keys, the rank will still be k, otherwise it will be k+1. To compute m

```python
def gf2_rank(rows):
    """
    Find rank of a matrix over GF2.

    The rows of the matrix are given as nonnegative integers, thought
    of as bit-strings.

    This function modifies the input list. Use gf2_rank(rows.copy())
    instead of gf2_rank(rows) to avoid modifying rows.
    """
    rank = 0
    while rows:
        pivot_row = rows.pop()
        if pivot_row:
            rank += 1
            lsb = pivot_row & -pivot_row
            for index, row in enumerate(rows):
                if row & lsb:
                    rows[index] = row ^ pivot_row
    return rank
```

### analysis: Detect if a value is a linear combination of others (command 2)

Let known_keys be a set of keys known and let k be its cardinal. To detect if a value v is a linear combination of elements of known_keys, I put them all in a GF(2) matrix where the rows are the keys and last row is the element. If I don't put v in the matrix, I have a matrix of size k * ln with k independent rows. Therefore the matrix rank is k. If I now add the value as the (k+1)-th row, if it is a linear combination of the keys, the rank will still be k, otherwise it will be k+1. To compute m

```python
def is_linear_combination(keys, test_value):
    rows = keys.copy()
    rows.append(test_value)
    n = len(rows)
    return gf2_rank(rows) < n
```

### exploitation: Full exploit

The complete exploit reads data from the input file, extracts the ln//3 first keys and then performs the fake values search. At the end, I recover the keystream with the function given in the original file and decrypt the flag. Flag:

```python
## Reading input
with open("output_steroid.txt", "r") as f:
    c = bytes.fromhex(f.readline())
    c = bytes_to_bits(c)
    public = eval(f.read())

## Recovering last ln//3 keys
ln = len(public)
keys = []
remaining = []
for v in public:
    if 0 in v:
        keys.append(v[0] + v[1])
    else:
        remaining.append(v)

## Fake search
while len(remaining) > 0:
    remaining2 = []
    for v in remaining:
        if is_linear_combination(keys, v[0]):
            keys.append(v[1])
        elif is_linear_combination(keys, v[1]):
            keys.append(v[0])
        else:
            remaining2.append(v)
    remaining = remaining2
    print(len(remaining))

## End
keystream = recover_keystream(keys, public)

flag = bits_to_bytes(xor(c, keystream))
print(flag)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PBCTF2021/Crypto/SteroidStream.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Crypto/SteroidStream.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
