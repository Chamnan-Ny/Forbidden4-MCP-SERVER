# keygen-me-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A85F0926A8FDEAEE`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/keygen-me-2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/keygen-me-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

The software has been updated. Can you find us a new product key for the program? A binary file was attached.

## Concept

The software has been updated. Can you find us a new product key for the program? A binary file was attached.

## Objective

Reproduce the documented solution for keygen-me-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

python, file, radare2

## Phases

### exploitation: Solution:

Inspecting the executable with Radare2 reveals that the program accepts the key only if a set of 12 constraints is met: For example, here is the first constraint: In words, this means that (ord(key[0]) + ord(key[1])) % 36 need to be equal 14. Note that ord is implemented in the program in a non-standard way. Translating the whole set of constraints to Python provides the following result: The script searches for a result which fulfills all the constrains, and prints it. The output: Using this ke

```python
import string

def ord2(c):
    o = ord(c)
    if o >= ord('0') and o = ord('A') and o <= ord('Z'):
        return o - ord('7')
    raise Exception("Invalid character: '{}'".format(c))

def uninit(k, arr):
    for i in arr:
        if k[i] == '?':
            return True
    return False
        
def c1(k):
    if uninit(k, [0, 1]):
        return True
    return (ord2(k[0]) + ord2(k[1])) % 36 == 14

def c2(k):
    if uninit(k, [2, 3]):
        return True
    return (ord2(k[2]) + ord2(k[3])) % 36 == 24

def c3(k):
    if uninit(k, [2, 0]):
        return True
    return (ord2(k[2]) - ord2(k[0])) % 36 == 6

def c4(k):
    if uninit(k, [1, 3, 5]):
        return True
    return (ord2(k[1]) + ord2(k[3]) + ord2(k[5])) % 36 == 4

def c5(k):
    if uninit(k, [2, 4, 6]):
        return True
    return (ord2(k[2]) + ord2(k[4]) + ord2(k[6])) % 36 == 13

def c6(k):
    if uninit(k, [3, 4, 5]):
        return True
    return (ord2(k[3]) + ord2(k[4]) + ord2(k[5])) % 36 == 22

def c7(k):
    if uninit(k, [6, 8, 10]):
        return True
    return (ord2(k[6]) + ord2(k[8]) + ord2(k[10])) % 36 == 31

def c8(k):
    if uninit(k, [1, 4, 7]):
        return True
    return (ord2(k[1]) + ord2(k[4]) + ord2(k[7])) % 36 == 7

def c9(k):
    if uninit(k, [9, 12, 15]):
        return True
    return (ord2(k[9]) + ord2(k[12]) + ord2(k[15])) % 36 == 20

def c10(k):
    if uninit(k, [13, 14, 15]):
        return True
    return (ord2(k[13]) + ord2(k[14]) + ord2(k[15])) % 36 == 12

def c11(k):
    if uninit(k, [8, 9, 10]):
        return True
    return (ord2(k[8]) + ord2(k[9]) + ord2(k[10])) % 36 == 27

def c12(k):
    if uninit(k, [7, 12, 13]):
        return True
    return (ord2(k[7]) + ord2(k[12]) + ord2(k[13])) % 36 == 23
        
ALPHA = string.ascii_uppercase + string.digits

def is_safe(k):
    for func in [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]:
        if not func(k):
            return False
    return True

def try_place(k, index):
    if index == 16:
        print ("".join(k))
        return True
    
    for i in range(len(ALPHA)):
        k[index] = ALPHA[i]
        if is_safe(k):
            if try_place(k, index+1):
                return True
    k[index] = '?'
    return False

k = ['?']*16
try_place(k, 0)
```

**Expected:** [0x08048500]> s sym.validate_key
[0x08048cb7]> pdf
/ (fcn) sym.validate_key 325
|   sym.validate_key (int arg_8h);
|           ; var int local_ch @ ebp-0xc
|           ; arg int arg_8h @ ebp+0x8
|           ; CALL XREF from main (0x8048e78)
|           0x08048cb7      55             push ebp
|           0x08048cb8      89e5           mov ebp, esp
|           0x08048cba      83ec18         sub esp, 0x18
|           0x08048cbd      83ec0c         sub esp, 0xc
|           0x08048cc0      ff7508         push dword [arg_8h]
|           0x08048cc3      e8e8f7ffff     call sym.imp.strlen         ; size_t strlen(const char *s)
|           0x08048cc8      83c410         add esp, 0x10
|           0x08048ccb      8945f4         mov dword [local_ch], eax
|           0x08048cce      8b45f4         mov eax, dword [local_ch]
|           0x08048cd1      83ec08         sub esp, 8
|           0x08048cd4      50             push eax
|           0x08048cd5      ff7508         push dword [arg_8h]
|        
...
[0x08048796]> pdf
/ (fcn) sym.key_constraint_01 85
|   sym.key_constraint_01 (int arg_8h);
|           ; var int local_4h @ ebp-0x4
|           ; arg int arg_8h @ ebp+0x8
|           ; CALL XREF

### exploitation: Solution: (command 2)

Inspecting the executable with Radare2 reveals that the program accepts the key only if a set of 12 constraints is met: For example, here is the first constraint: In words, this means that (ord(key[0]) + ord(key[1])) % 36 need to be equal 14. Note that ord is implemented in the program in a non-standard way. Translating the whole set of constraints to Python provides the following result: The script searches for a result which fulfills all the constrains, and prints it. The output: Using this ke

```bash
./activate A4G8MSBHA7AAAWD3
Product Activated Successfully: <REDACTED_FLAG>
```

**Expected:** [0x08048500]> s sym.validate_key
[0x08048cb7]> pdf
/ (fcn) sym.validate_key 325
|   sym.validate_key (int arg_8h);
|           ; var int local_ch @ ebp-0xc
|           ; arg int arg_8h @ ebp+0x8
|           ; CALL XREF from main (0x8048e78)
|           0x08048cb7      55             push ebp
|           0x08048cb8      89e5           mov ebp, esp
|           0x08048cba      83ec18         sub esp, 0x18
|           0x08048cbd      83ec0c         sub esp, 0xc
|           0x08048cc0      ff7508         push dword [arg_8h]
|           0x08048cc3      e8e8f7ffff     call sym.imp.strlen         ; size_t strlen(const char *s)
|           0x08048cc8      83c410         add esp, 0x10
|           0x08048ccb      8945f4         mov dword [local_ch], eax
|           0x08048cce      8b45f4         mov eax, dword [local_ch]
|           0x08048cd1      83ec08         sub esp, 8
|           0x08048cd4      50             push eax
|           0x08048cd5      ff7508         push dword [arg_8h]
|        
...
[0x08048796]> pdf
/ (fcn) sym.key_constraint_01 85
|   sym.key_constraint_01 (int arg_8h);
|           ; var int local_4h @ ebp-0x4
|           ; arg int arg_8h @ ebp+0x8
|           ; CALL XREF

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/keygen-me-2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/keygen-me-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
