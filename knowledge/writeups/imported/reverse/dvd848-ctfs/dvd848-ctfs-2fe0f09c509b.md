# circuit123

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C52959F10D842D31`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/circuit123.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/circuit123.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you crack the key to decrypt map2 for us? The key to map1 is 11443513758266689915. Map1.txt: Map2.txt: Hint: Have you heard of z3?

## Concept

Can you crack the key to decrypt map2 for us? The key to map1 is 11443513758266689915. Map1.txt: Map2.txt: Hint: Have you heard of z3?

## Objective

Reproduce the documented solution for circuit123 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file, z3

## Phases

### analysis: Description:

Can you crack the key to decrypt map2 for us? The key to map1 is 11443513758266689915. Map1.txt: Map2.txt: Hint: Have you heard of z3?

```python
#!/usr/bin/python2

from hashlib import sha512
import sys

def verify(x, chalbox):
    length, gates, check = chalbox
    b = [(x >> i) & 1 for i in range(length)]
    for name, args in gates:
        if name == 'true':
            b.append(1)
        else:
            u1 = b[args[0][0]] ^ args[0][1]
            u2 = b[args[1][0]] ^ args[1][1]
            if name == 'or':
                b.append(u1 | u2)
            elif name == 'xor':
                b.append(u1 ^ u2)
    return b[check[0]] ^ check[1]
    
def dec(x, w):
    z = int(sha512(str(int(x))).hexdigest(), 16)
    return '{:x}'.format(w ^ z).decode('hex')

if __name__ == '__main__':
    if len(sys.argv)  '
        print 'Example: Try Running ' + sys.argv[0] + ' 11443513758266689915 map1.txt'
        exit(1)
    with open(sys.argv[2], 'r') as f:
        cipher, chalbox = eval(f.read())
    
    key = int(sys.argv[1]) % (1 << chalbox[0])
    print 'Attempting to decrypt ' + sys.argv[2] + '...'
    if verify(key, chalbox):
        print 'Congrats the flag for ' + sys.argv[2] + ' is:', dec(key, cipher)
    else:
        print 'Wrong key for ' + sys.argv[2] + '.'
```

**Expected:** (1091562780682878452932647567206562803258945860781462102555439111325671293639822353361220777655154004326830877696329866178864341430343894025596404608627826L, (64, [('true', []), ('xor', [(0, False), (64, False)]), ('xor', [(65, False), (64, True)]), ('or', [(64, True), (64, False)]), ('or', [(0, True), (64, False)]), ('or', [(67, True), (68, True)]), ..., ('or', [(560, False), (567, False)]), ('or', [(553, False), (568, False)]), ('or', [(538, False), (569, False)])], (570, True)))
...
(11290419911155290710690302751351816427340816196576026120444648063369847565343076531411187044376577503480139343099182304342421923153437113486849423485713547L, (128, [('true', []), ('xor', [(0, False), (64, False)]), ('xor', [(129, False), (128, True)]), ('or', [(64, True), (128, False)]), ('or', [(0, True), (128, False)]), ('or', [(131, True), (132, True)]), ('or', [(0, True), (64, True)]), ..., ('or', [(1076, False), (1139, False)])], (1140, True)))

### exploitation: Solution:

We can see that the key is decomposed into an array of bits: This array is later extended by a series of logical gates read from the map file: Finally one last calculation is made, forcing the result to match some expected result read from the file: Therefore, we can actually say that the key is any number which complies with the set of constrains tested in verify(). This is a task for a constraint solver such as z3. We only need some minor modifications in order to solve the set of constraints

```python
b = [(x >> i) & 1 for i in range(length)]
```

### exploitation: Solution: (command 2)

We can see that the key is decomposed into an array of bits: This array is later extended by a series of logical gates read from the map file: Finally one last calculation is made, forcing the result to match some expected result read from the file: Therefore, we can actually say that the key is any number which complies with the set of constrains tested in verify(). This is a task for a constraint solver such as z3. We only need some minor modifications in order to solve the set of constraints

```python
for name, args in gates:
        if name == 'true':
            b.append(1)
        else:
            u1 = b[args[0][0]] ^ args[0][1]
            u2 = b[args[1][0]] ^ args[1][1]
            if name == 'or':
                b.append(u1 | u2)
            elif name == 'xor':
                b.append(u1 ^ u2)
```

### exploitation: Solution: (command 3)

We can see that the key is decomposed into an array of bits: This array is later extended by a series of logical gates read from the map file: Finally one last calculation is made, forcing the result to match some expected result read from the file: Therefore, we can actually say that the key is any number which complies with the set of constrains tested in verify(). This is a task for a constraint solver such as z3. We only need some minor modifications in order to solve the set of constraints

```python
return b[check[0]] ^ check[1]
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/circuit123.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/circuit123.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
