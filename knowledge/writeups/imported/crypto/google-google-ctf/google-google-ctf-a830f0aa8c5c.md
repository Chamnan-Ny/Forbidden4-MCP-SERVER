# GCTF'23 - Old School (RE)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E34A7EC17FE2E74B`
> Repository: google/google-ctf
> Original path: 2023/quals/rev-oldschool/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-oldschool/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2023
**Difficulty:** 

## Description

This challenge takes you back to the (good) old days of crackmes.de. Your goal for this challenge is to write a "keygen", a program that generates valid passwords for arbitrary given usernames. You are also given flag_maker.py that contains a list of usernames that you have to find their corresponding passwords. Once you find all passwords, run the script and you will get the flag.*

## Concept

This challenge takes you back to the (good) old days of crackmes.de. Your goal for this challenge is to write a "keygen", a program that generates valid passwords for arbitrary given usernames. You are also given flag_maker.py that contains a list of usernames that you have to find their corresponding passwords. Once you find all passwords, run the script and you will get the flag.*

## Objective

Reproduce the documented solution for GCTF'23 - Old School (RE) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Username Processing
- Username Processing (command 2)
- Password Processing

## Tools

python, strings

## Phases

### analysis: Introduction

As the description states, this challenge takes you back to the old days of crackmes.de, before the CTFs were made. Challenge is about writing a *KeyGen*. Instead of asking for a flag and verifying it, the program asks for a valid username/password combination. To get the flag you need to find the passwords for 50 randomly generated usernames and replace it in the flag_maker.py script which computes the flag. The challenge implements a mini GUI (from scratch) using ncurses library. It also imple

```python
pairs = [
    ('ispoleetmoreyeah1338', '{password}'),  # Correct password: <REDACTED_SECRET>
    # ...
    ('UlTVDrBlCmXmFBmwLLKX', '{password}')   # MGWH5-9B4T5-F3AL4-NRF74-A23V3
]

print('<REDACTED_FLAG>' + hashlib.sha1(b'|'.join(f'{u}:{p}'.encode('utf-8') for u, p in pairs)).hexdigest() + '}')
```

### analysis: Username Processing

The username is processed into groups of 4 characters. The characters from each group are converted into 28-bit numbers (each character is a 7-bit ASCII). 3 of these bits are selected to become the key for the Feistel Network (see below) and the remaining 25-bits are added as three 5-bit numbers into a 5xN matrix. The selection of the 3 (out of 28) bits in each group is determined by a set of 32 triplets that indicate the bit indices in this 28-bit number: For instance, the first triplet {3, 10,

```c
for (k=1; k<1 + feistel_key & 7; ++k) {
    p = (8121 * p + 28411) % 134456;
}
```

**Expected:** { 3, 10, 22}
{ 4, 12, 16}
{20, 13, 22}
{13, 22, 19}
{14, 13, 12}
{23,  7, 19}
{14, 20,  1}
{11,  7, 24}
{25, 11, 13}
{ 8, 9,   1}
{12, 7,  20}
{21, 19, 16}
{ 6, 23,  7}
{10, 18, 17}
{ 2, 11,  4}
{ 3, 10, 12}
{ 5, 26,  8}
{ 6, 15,  4}
{10,  0, 15}
{ 1, 14,  9}
{11,  7,  1}
{25,  1, 23}
{ 1,  9, 24}
{15, 23, 19}
{16, 22, 15}
{12,  4, 23}
{19, 24,  5}
{19,  8, 13}
{18,  1, 21}
{ 7,  4, 19}
{25,  8, 17}
{14,  6, 23}

### analysis: Username Processing (command 2)

The username is processed into groups of 4 characters. The characters from each group are converted into 28-bit numbers (each character is a 7-bit ASCII). 3 of these bits are selected to become the key for the Feistel Network (see below) and the remaining 25-bits are added as three 5-bit numbers into a 5xN matrix. The selection of the 3 (out of 28) bits in each group is determined by a set of 32 triplets that indicate the bit indices in this 28-bit number: For instance, the first triplet {3, 10,

Documented artifact:
F(r, k) = ROL(r, 3) ^ ~ROL(k, 1)

**Expected:** { 3, 10, 22}
{ 4, 12, 16}
{20, 13, 22}
{13, 22, 19}
{14, 13, 12}
{23,  7, 19}
{14, 20,  1}
{11,  7, 24}
{25, 11, 13}
{ 8, 9,   1}
{12, 7,  20}
{21, 19, 16}
{ 6, 23,  7}
{10, 18, 17}
{ 2, 11,  4}
{ 3, 10, 12}
{ 5, 26,  8}
{ 6, 15,  4}
{10,  0, 15}
{ 1, 14,  9}
{11,  7,  1}
{25,  1, 23}
{ 1,  9, 24}
{15, 23, 19}
{16, 22, 15}
{12,  4, 23}
{19, 24,  5}
{19,  8, 13}
{18,  1, 21}
{ 7,  4, 19}
{25,  8, 17}
{14,  6, 23}

### analysis: Password Processing

The processing of the password is simpler. First, there are some sanity checks to ensure that it is in XXXXX-YYYYY-ZZZZZ-WWWWW-KKKKK serial number format (5 groups of 5 characters each). Each character can get one of the following 32 values: That is, each character contributes 5 bits to the matrix. That is, the password produces a 5x5 matrix. Then, the SBox from Shamesh algorithm is applied to this matrix, followed by a XOR with another constant matrix. Then, there is the *ShiftRows* step from t

**Expected:** 23456789ABCDEFGHJKLMNPQRSTUVWXYZ

### analysis: Anti-Debugging Protections

To make reversing harder, the program is shielded with some Anti-Debugging and Anti-Analysis protections. All strings are obfuscated using a novel technique called Compile Time String Obfuscation* using templates. The second Anti-Debugging protection is more sneaky. First a handmade, inline assembly is used to check if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.This code is inserted into severa

Documented artifact:
.intel_syntax noprefix;
        push ebx               /* backup ebx */
        xor  ecx, ecx          
        movd eax, 0x22bc       /* obfuscate syscall to confuse decompiler */
        cwd                    
        movd ebx, 0x156        /* eax = 0x1a = ptrace */
        idiv bx                
        xor  ebx, ebx          /* PTRACE_TRACEME */
        xor  edx, edx          
        or   dl, 1             
        xor  esi, esi          
        int  0x80              /* do syscall */
        nop                    
        /* eax is 0 or -1 (-1 mean debugger precense) */
        neg eax                /* -1 ~> 0, 0 ~> 1 */
        movd %0, eax           /* store result */
        pop ebx
        .att_syntax noprefix;
        : "=r" (is_debugged)

**Fallback:** if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.

### analysis: Anti-Debugging Protections (command 2)

To make reversing harder, the program is shielded with some Anti-Debugging and Anti-Analysis protections. All strings are obfuscated using a novel technique called Compile Time String Obfuscation* using templates. The second Anti-Debugging protection is more sneaky. First a handmade, inline assembly is used to check if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.This code is inserted into severa

```c
int lcg_seed = 31337;

CHECK_DEBUGGER;
if (is_debugged) {
    // Debugger detected. Modify LCG seed.
    lcg_seed += 7;
}
```

**Fallback:** if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.

### analysis: Anti-Debugging Protections (command 3)

To make reversing harder, the program is shielded with some Anti-Debugging and Anti-Analysis protections. All strings are obfuscated using a novel technique called Compile Time String Obfuscation* using templates. The second Anti-Debugging protection is more sneaky. First a handmade, inline assembly is used to check if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.This code is inserted into severa

```c
if (is_debugged) {
    // Debugger detected. Flip the wrong bit.
    for (int q=0; q<32; ++q) {
        xor_array[q] ^= 0x4;
    }
} else {
    for (int q=0; q<32; ++q) {
        xor_array[q] ^= 0x2;  // Flip the correct bit.
    }
}
```

**Fallback:** if the debugger is present by making a ptrace system call: Due to the way that this code is written, the decompiler fails to understand what it does.

### exploitation: Expected Solution

For this challenge you are given a set of random usernames and you are asked to find the corresponding passwords. Given a username usr you have to work forward to generate the final matrix, find its inverse and then work backwards to find the password: <REDACTED_SECRET> of all, we you will have to bypass the anti-debugging protections and fix the “constant” tables: Function usr_to_matrix_fwd applies the forward encryption to generate a 5x5 matrix from a username: Then function calc_matrix_mod_inv computes t

```python
def crack_pwd_from_usr(usr: str) -> str:
  """Cracks the password from a given username."""  
  # Step 1: Apply forward algorithm to get username matrix.
  usrmat = usr_to_matrix_fwd(usr)

  # Step 2: Find the modular inverse of the username matrix.
  # If it does not exist, an exception will be raised.
  invmat = calc_matrix_mod_inv(usrmat, 32)
  
  # Step 3: Apply backward algorithm to get the password from inverse matrix.
  pwd = <REDACTED_SECRET>

  return pwd
```

### exploitation: Expected Solution (command 2)

For this challenge you are given a set of random usernames and you are asked to find the corresponding passwords. Given a username usr you have to work forward to generate the final matrix, find its inverse and then work backwards to find the password: <REDACTED_SECRET> of all, we you will have to bypass the anti-debugging protections and fix the “constant” tables: Function usr_to_matrix_fwd applies the forward encryption to generate a 5x5 matrix from a username: Then function calc_matrix_mod_inv computes t

```python
# Fix the constant arrays that are modified in Anti-Debugging checks.
for q in range(32):
    xor_array[q] ^= 0x2

    feistel_key_triplets[q][0], feistel_key_triplets[q][1] = (
      feistel_key_triplets[q][1], feistel_key_triplets[q][0])
```

### exploitation: Expected Solution (command 3)

For this challenge you are given a set of random usernames and you are asked to find the corresponding passwords. Given a username usr you have to work forward to generate the final matrix, find its inverse and then work backwards to find the password: <REDACTED_SECRET> of all, we you will have to bypass the anti-debugging protections and fix the “constant” tables: Function usr_to_matrix_fwd applies the forward encryption to generate a 5x5 matrix from a username: Then function calc_matrix_mod_inv computes t

```python
def usr_to_matrix_fwd(usr: str) -> List[List[int]]:
  """Transforms a username into a matrix (FORWARD ALGORITHM)."""
  assert len(usr) == 20

  p = 31337
  feistel_key = ''
  usrcols = 0
  keylen = 0
  usrmat = []

  for i in range(0, len(usr), 4):
    b = (((usr[i + 0] & 0x7F) > (q + 1)) > 2) | (usrmat[3][i] >  5) & 0x1F
    usrmat[2][i] = ((L >> 10) & 0x3) | (R & 0x1C)
    usrmat[3][i] =  (R >>  5) & 0x1F
    usrmat[4][i] =  (R >> 10) & 0x1F

  return usrmat
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/rev-oldschool/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-oldschool/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
