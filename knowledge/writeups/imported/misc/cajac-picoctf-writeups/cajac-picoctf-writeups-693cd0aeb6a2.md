# PW Crack 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5043D4E2DD36EFFE`
> Repository: Cajac/picoCTF-Writeups
> Original path: Beginner_picoMini_2022/General_Skills/PW_Crack_3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Beginner PicoMini 2022
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/247

## Concept

Challenge link: https://learn.cylabacademy.org/library/247

## Objective

Reproduce the documented solution for PW Crack 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/247

**Expected:** Level: Medium
Points: 75
Tags: Beginner picoMini 2022, General Skills, password_cracking, hashing
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you crack the password to get the flag?

Download the password checker here and you'll need the encrypted flag and the hash in the same directory too.

There are 7 potential passwords with 1 being correct. You can find these by examining the password checker script.

Hints:
1. To view the level3.hash.bin file in the webshell, do: $ bvi level3.hash.bin
2. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The description suggests that we should brute force the solution but lets check if there is a faster way. In many easier challenges you can sometimes just Google for the hash to find the corresponding plain text for it. So lets try that. Get the hash But if you Google for it, you are probably not going to find the answer. The challenge creator was too smart for that. So let's write a brute fo

```python
import hashlib

### THIS FUNCTION WILL NOT HELP YOU FIND THE FLAG --LT ########################
def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)        
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])
###############################################################################

flag_enc = open('level3.flag.txt.enc', 'rb').read()
correct_pw_hash = open('level3.hash.bin', 'rb').read()

def hash_pw(pw_str):
    pw_bytes = bytearray()
    pw_bytes.extend(pw_str.encode())
    m = hashlib.md5()
    m.update(pw_bytes)
    return m.digest()

def level_3_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")

level_3_pw_check()

# The strings below are 7 possibilities for the correct password. 
#   (Only 1 is correct)
pos_pw_list = ["f09e", "4dcf", "87ab", "dba8", "752e", "3961", "f159"]
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/PW_Crack_3]
└─$ xxd -p level3.hash.bin
65d9c68e03807969851a83b28bbebed1

### exploitation: Solution (command 2)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The description suggests that we should brute force the solution but lets check if there is a faster way. In many easier challenges you can sometimes just Google for the hash to find the corresponding plain text for it. So lets try that. Get the hash But if you Google for it, you are probably not going to find the answer. The challenge creator was too smart for that. So let's write a brute fo

```python
def level_3_pw_check(user_pw):
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/PW_Crack_3]
└─$ xxd -p level3.hash.bin
65d9c68e03807969851a83b28bbebed1

### exploitation: Solution (command 3)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) The description suggests that we should brute force the solution but lets check if there is a faster way. In many easier challenges you can sometimes just Google for the hash to find the corresponding plain text for it. So lets try that. Get the hash But if you Google for it, you are probably not going to find the answer. The challenge creator was too smart for that. So let's write a brute fo

```python
for pw in pos_pw_list:
    print("Testing password: %s" % pw)
    level_3_pw_check(pw)
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/Beginner_picoMini_2022/General_Skills/PW_Crack_3]
└─$ xxd -p level3.hash.bin
65d9c68e03807969851a83b28bbebed1

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/248

**Expected:** Level: Medium
Points: 85
Tags: Beginner picoMini 2022, General Skills, password_cracking, hashing
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you crack the password to get the flag?

Download the password checker here and you'll need the encrypted flag and the hash in the same directory too.

There are 100 potential passwords with only 1 being correct. You can find these by examining the password checker script.

Hints:
1. A for loop can help you do many things very quickly.
2. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenge the description suggests that we should brute force the solution. So let's write a brute forcer by changing the level_4_pw_check function slightly We also need to add code to iterate through the array of possible passwords We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the re

```python
import hashlib

### THIS FUNCTION WILL NOT HELP YOU FIND THE FLAG --LT ########################
def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)        
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])
###############################################################################

flag_enc = open('level4.flag.txt.enc', 'rb').read()
correct_pw_hash = open('level4.hash.bin', 'rb').read()

def hash_pw(pw_str):
    pw_bytes = bytearray()
    pw_bytes.extend(pw_str.encode())
    m = hashlib.md5()
    m.update(pw_bytes)
    return m.digest()

def level_4_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")

level_4_pw_check()

# The strings below are 100 possibilities for the correct password. 
#   (Only 1 is correct)
pos_pw_list = ["8c86", "7692", "a519", "3e61", "7dd6", "8919", "aaea", "f34b", "d9a2", "39f7", "626b", "dc78", "2a98", "7a85", "cd15", "80fa", "8571", "2f8a", "2ca6", "7e6b", "9c52", "7423", "a42c", "7da0", "95ab", "7de8", "6537", "ba1e", "4fd4", "20a0", "8a28", "2801", "2c9a", "4eb1", "22a5", "c07b", "1f39", "72bd", "97e9", "affc", "4e41", "d039", "5d30", "d13f", "c264", "c8be", "2221", "37ea", "ca5f", "fa6b", "5ada", "607a", "e469", "5681", "e0a4", "60aa", "d8f8", "8f35", "9474", "be73", "ef80", "ea43", "9f9e", "77d7", "d766", "55a0", "dc2d", "a970", "df5d", "e747", "dc69", "cc89", "e59a", "4f68", "14ff", "7928", "36b9", "eac6", "5c87", "da48", "5c1d", "9f63", "8b30", "5534", "2434", "4a82", "d72c", "9b6b", "73c5", "1bcf", "c739", "6c31", "e138", "9e77", "ace1", "2ede", "32e0", "3694", "fc92", "a7e2"]
```

### exploitation: Solution (command 2)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenge the description suggests that we should brute force the solution. So let's write a brute forcer by changing the level_4_pw_check function slightly We also need to add code to iterate through the array of possible passwords We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the re

```python
def level_4_pw_check(user_pw):
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Correct password is: %s" % user_pw)
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
```

### exploitation: Solution (command 3)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenge the description suggests that we should brute force the solution. So let's write a brute forcer by changing the level_4_pw_check function slightly We also need to add code to iterate through the array of possible passwords We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the re

```python
for pw in pos_pw_list:
    level_4_pw_check(pw)
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/249

**Expected:** Level: Medium
Points: 100
Tags: Beginner picoMini 2022, General Skills, password_cracking, hashing
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Can you crack the password to get the flag?
 
Download the password checker here and you'll need the encrypted flag and the hash in the same directory too. 

Here's a dictionary with all possible passwords based on the password conventions we've seen so far.

Hints:
1. Opening a file in Python is crucial to using the provided dictionary.
2. You may need to trim the whitespace from the dictionary word before hashing. 
   Look up the Python string function, strip
3. The str_xor function does not need to be reverse engineered for this challenge.

### exploitation: Solution

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenges we brute force the solution. First we change the level_5_pw_check function slightly Then we also add code to iterate through the dictionary We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the references below.

```python
import hashlib

### THIS FUNCTION WILL NOT HELP YOU FIND THE FLAG --LT ########################
def str_xor(secret, key):
    #extend key to secret length
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key = new_key + key[i]
        i = (i + 1) % len(key)        
    return "".join([chr(ord(secret_c) ^ ord(new_key_c)) for (secret_c,new_key_c) in zip(secret,new_key)])
###############################################################################

flag_enc = open('level5.flag.txt.enc', 'rb').read()
correct_pw_hash = open('level5.hash.bin', 'rb').read()

def hash_pw(pw_str):
    pw_bytes = bytearray()
    pw_bytes.extend(pw_str.encode())
    m = hashlib.md5()
    m.update(pw_bytes)
    return m.digest()

def level_5_pw_check():
    user_pw = input("Please enter correct password for flag: ")
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
    print("That password is incorrect")

level_5_pw_check()
```

### exploitation: Solution (command 2)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenges we brute force the solution. First we change the level_5_pw_check function slightly Then we also add code to iterate through the dictionary We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the references below.

```python
def level_5_pw_check(user_pw):
    user_pw_hash = hash_pw(user_pw)
    
    if( user_pw_hash == correct_pw_hash ):
        print("Correct password is: %s" % user_pw)
        print("Welcome back... your flag, user:")
        decryption = str_xor(flag_enc.decode(), user_pw)
        print(decryption)
        return
```

### exploitation: Solution (command 3)

Let's start with analysing the Python script. The script looks like this (with some empty lines removed) Just like the previous challenges we brute force the solution. First we change the level_5_pw_check function slightly Then we also add code to iterate through the dictionary We can leave the rest of the code unchanged. Finally, we run the brute forcer to get the flag For additional information, please see the references below.

```python
pos_pw_list = open("dictionary.txt", "r").readlines()

for pw in pos_pw_list:
    level_5_pw_check(pw.strip())
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Beginner_picoMini_2022/General_Skills/PW_Crack_3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_3.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_4.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Beginner_picoMini_2022/General_Skills/PW_Crack_5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
