# Comprehensive 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A978C3FFEA2F832B`
> Repository: apoirrier/CTFs-writeups
> Original path: TJCTF2020/Reversing/Comprehensive2.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/Comprehensive2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** TJCTF 2020
**Difficulty:** 

## Description

Here we have an encrypted message m using a key n. We know the message is 63 characters long using lowercase letters and symbols. It holds the flag ( appear only once), and there are 5 spaces in the message. On the other hand, the key is only lowercase characters and has 7 characters. Let's have a closer look at the encryption. We have a definition of a 3D array, then it is flattened. The code above is equivalent to: Let's now reverse how the array is constructed. In each cell of the final array, a xor between 4 values happen. The following explains the indexes that are xored together:

## Concept

Reproduce the documented solution for Comprehensive 2 and recover the flag.

## Objective

Reproduce the documented solution for Comprehensive 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

We know that <REDACTED_FLAG>

```python
big_one = [[[j//3 for i in range(j + k, j + k + 3)] for j in range (0, 21, 3)] for k in range(0, 63, 21)]
coord1 = [x for z in big_one for y in z for x in y]
big_one = [[[i - j - k for i in range(j + k, j + k + 3)] for j in range (0, 21, 3)] for k in range(0, 63, 21)]
coord2 = [x for z in big_one for y in z for x in y]
big_one = [[[k // 21 for i in range(j + k, j + k + 3)] for j in range (0, 21, 3)] for k in range(0, 63, 21)]
coord3 = [x for z in big_one for y in z for x in y]

def verify(begin, n):
    for i in range(begin, begin+6):
        # Determine which case we are in
        free_coord = -1
        if coord1[i] == coord2[i]:
            free_coord = coord3[i]
        if coord3[i] == coord2[i]:
            free_coord = coord1[i]
        if coord1[i] == coord3[i]:
            free_coord = coord2[i]
        
        if free_coord == -1:
            # Case 2
            if (n[coord1[i]] == -1) + (n[coord2[i]] == -1) + (n[coord3[i]] == -1) == 0:
                # We know all 3 coords
                if n[coord1[i]] ^ n[coord2[i]] ^ n[coord3[i]] != ord(known[i-begin]) ^ output[i]:
                    return False
            if (n[coord1[i]] == -1) + (n[coord2[i]] == -1) + (n[coord3[i]] == -1) == 1:
                # We know 2 of them
                if n[coord1[i]] == -1:
                    n[coord1[i]] = ord(known[i-begin]) ^ output[i] ^ n[coord2[i]] ^ n[coord3[i]]
                if n[coord2[i]] == -1:
                    n[coord2[i]] = ord(known[i-begin]) ^ output[i] ^ n[coord1[i]] ^ n[coord3[i]]
                if n[coord3[i]] == -1:
                    n[coord3[i]] = ord(known[i-begin]) ^ output[i] ^ n[coord1[i]] ^ n[coord2[i]]
            continue
        # This is case 1
        if n[free_coord] == -1:
            # The remaining coord is still free
            n[free_coord] = ord(known[i-begin]) ^ output[i]   
        else:
            if n[free_coord] != ord(known[i-begin]) ^ output[i]:
                return False
    # Finally, check all characters in n are alphabetic lowercase
    for c in n:
        if c != -1 and chr(c) not in a:
            return False
    return True
```

**Expected:** gives us some constraints on the characters appearing in the password.

### exploitation: Solution (command 2)

We know that <REDACTED_FLAG>

```python
# Helper function, returns first index of unknown char in password
def find_1(n):
    for i in range(len(n)):
        if n[i] == -1:
            return i
    return -1

def brute_force(begin, original_n):
    i = find_1(original_n)
    if i == -1:
        # password is full
        m = decrypt(original_n)
        if m.count(ord('}')) == 1 and m.count(ord(' ')) == 5:
            # We verify if constraints are ok
            print("Seems ok for position ", begin)
            print(original_n)
            print("".join([chr(c) for c in m]))
        return
    # else we do not know char i in password, let's bruteforce it.
    for z in a:
        n = [c for c in original_n]
        n[i] = ord(z)
        if verify(begin, n):
            brute_force(begin, n)
```

**Expected:** gives us some constraints on the characters appearing in the password.

### exploitation: Solution (command 3)

We know that <REDACTED_FLAG>

```python
known = "<REDACTED_FLAG>"
for begin in range(56):
    n = [-1]*7
    if verify(begin, n):
        original_n = [c for c in n]
        brute_force(begin, original_n)
# hata o sagashiteimasu ka? dozo, .
```

**Expected:** gives us some constraints on the characters appearing in the password.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TJCTF2020/Reversing/Comprehensive2.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Reversing/Comprehensive2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
