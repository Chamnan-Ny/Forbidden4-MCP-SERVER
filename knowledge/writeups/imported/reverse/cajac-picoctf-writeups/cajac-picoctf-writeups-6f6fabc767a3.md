# bloat.py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD6AE91D8DD4BB90`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/bloat.py.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/bloat.py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/256

## Concept

Challenge link: https://learn.cylabacademy.org/library/256

## Objective

Reproduce the documented solution for bloat.py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- First iteration of deobfuscation
- First iteration of deobfuscation (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/256

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2022, Reverse Engineering, obfuscation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you get the flag?

Run this Python program in the same directory as this encrypted flag.

Hints:
(None)

### exploitation: Solution

Let's start by looking at the Python source code given Oh, well. Obfuscation was the word.

```python
import sys
a = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~ "
def arg133(arg432):
  if arg432 == a[71]+a[64]+a[79]+a[79]+a[88]+a[66]+a[71]+a[64]+a[77]+a[66]+a[68]:
    return True
  else:
    print(a[51]+a[71]+a[64]+a[83]+a[94]+a[79]+a[64]+a[82]+a[82]+a[86]+a[78]+\
a[81]+a[67]+a[94]+a[72]+a[82]+a[94]+a[72]+a[77]+a[66]+a[78]+a[81]+\
a[81]+a[68]+a[66]+a[83])
    sys.exit(0)
    return False
def arg111(arg444):
  return arg122(arg444.decode(), a[81]+a[64]+a[79]+a[82]+a[66]+a[64]+a[75]+\
a[75]+a[72]+a[78]+a[77])
def arg232():
  return input(a[47]+a[75]+a[68]+a[64]+a[82]+a[68]+a[94]+a[68]+a[77]+a[83]+\
a[68]+a[81]+a[94]+a[66]+a[78]+a[81]+a[81]+a[68]+a[66]+a[83]+\
a[94]+a[79]+a[64]+a[82]+a[82]+a[86]+a[78]+a[81]+a[67]+a[94]+\
a[69]+a[78]+a[81]+a[94]+a[69]+a[75]+a[64]+a[70]+a[25]+a[94])
def arg132():
  return open('flag.txt.enc', 'rb').read()
def arg112():
  print(a[54]+a[68]+a[75]+a[66]+a[78]+a[76]+a[68]+a[94]+a[65]+a[64]+a[66]+\
a[74]+a[13]+a[13]+a[13]+a[94]+a[88]+a[78]+a[84]+a[81]+a[94]+a[69]+\
a[75]+a[64]+a[70]+a[11]+a[94]+a[84]+a[82]+a[68]+a[81]+a[25])
def arg122(arg432, arg423):
    arg433 = arg423
    i = 0
    while len(arg433) < len(arg432):
        arg433 = arg433 + arg423[i]
        i = (i + 1) % len(arg423)        
    return "".join([chr(ord(arg422) ^ ord(arg442)) for (arg422,arg442) in zip(arg432,arg433)])
arg444 = arg132()
arg432 = arg232()
arg133(arg432)
arg112()
arg423 = arg111(arg444)
print(arg423)
sys.exit(0)
```

### analysis: First iteration of deobfuscation

Let's try starting to make some sense of this by looking up all string concatenations. This can be done in an interactive Python session like this If we also insert some empty lines before and after each function declaration we get this This is actually all we need. We now have the correct password and can get the flag

```python
>>> a = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~ "
>>> a[71]+a[64]+a[79]+a[79]+a[88]+a[66]+a[71]+a[64]+a[77]+a[66]+a[68]
'happychance'
```

### analysis: First iteration of deobfuscation (command 2)

Let's try starting to make some sense of this by looking up all string concatenations. This can be done in an interactive Python session like this If we also insert some empty lines before and after each function declaration we get this This is actually all we need. We now have the correct password and can get the flag

```python
import sys

a = "!\"#$%&'()*+,-./0123456789:;?@ABCDEFGHIJKLMNOPQRSTUVWXYZ"+ \
            "[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~ "
            
def arg133(arg432):
  if arg432 == 'happychance':
    return True
  else:
    print('That password is incorrect')
    sys.exit(0)
    return False
    
def arg111(arg444):
  return arg122(arg444.decode(), 'rapscallion')

def arg232():
  return input('Please enter correct password for flag: ')
  
def arg132():
  return open('flag.txt.enc', 'rb').read()
  
def arg112():
  print('Welcome back... your flag, user:')
  
def arg122(arg432, arg423):
    arg433 = arg423
    i = 0
    while len(arg433) < len(arg432):
        arg433 = arg433 + arg423[i]
        i = (i + 1) % len(arg423)        
    return "".join([chr(ord(arg422) ^ ord(arg442)) for (arg422,arg442) in zip(arg432,arg433)])
    
arg444 = arg132()
arg432 = arg232()
arg133(arg432)
arg112()
arg423 = arg111(arg444)
print(arg423)
sys.exit(0)
```

### analysis: First iteration of deobfuscation (command 3)

Let's try starting to make some sense of this by looking up all string concatenations. This can be done in an interactive Python session like this If we also insert some empty lines before and after each function declaration we get this This is actually all we need. We now have the correct password and can get the flag

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/Bloat.py]
└─$ python bloat.flag.py
Please enter correct password for flag: happychance
Welcome back... your flag, user:
<REDACTED_FLAG>
```

### analysis: Second iteration of deobfuscation

But let's keep going for practice and give the functions and global variables better names. arg133 can be verify_pw arg232 can be read_pw arg132 can be read_enc_flag arg112 can be greeting arg444 can be flag arg432 can be password The string a is now unused and can be removed. The code now looks like this

```python
import sys
            
def verify_pw(password):
  if password == 'happychance':
    return True
  else:
    print('That password is incorrect')
    sys.exit(0)
    return False
    
def arg111(flag):
  return arg122(flag.decode(), 'rapscallion')

def read_pw():
  return input('Please enter correct password for flag: ')
  
def read_enc_flag():
  return open('flag.txt.enc', 'rb').read()
  
def greeting():
  print('Welcome back... your flag, user:')
  
def arg122(arg432, arg423):
    arg433 = arg423
    i = 0
    while len(arg433) < len(arg432):
        arg433 = arg433 + arg423[i]
        i = (i + 1) % len(arg423)        
    return "".join([chr(ord(arg422) ^ ord(arg442)) for (arg422,arg442) in zip(arg432,arg433)])
    
flag = read_enc_flag()
password = <REDACTED_SECRET>
verify_pw(password)
greeting()
arg423 = arg111(flag)
print(arg423)
sys.exit(0)
```

### analysis: Third iteration of deobfuscation and simplification

If we look closely we can see that the decryption of the flag is independent from the happychance password. So the functions for promping and verifying that password can be removed. As well as the greeting. Let's also remove the sys module and the unnecessary last call to sys.exit. Then we have this

```python
def arg111(flag):
  return arg122(flag.decode(), 'rapscallion')
  
def read_enc_flag():
  return open('flag.txt.enc', 'rb').read()
  
def arg122(arg432, arg423):
    arg433 = arg423
    i = 0
    while len(arg433) < len(arg432):
        arg433 = arg433 + arg423[i]
        i = (i + 1) % len(arg423)        
    return "".join([chr(ord(arg422) ^ ord(arg442)) for (arg422,arg442) in zip(arg432,arg433)])
    
flag = read_enc_flag()
arg423 = arg111(flag)
print(arg423)
```

### analysis: Fourth iteration of deobfuscation and simplification

Ah, I've made a minor mistake. The variable flag should rather be called enc_flag since the plaintext flag is arg423. Let's give the function arg122 a new name, say decode_flag. Let's also change the name of the functions arguments. We then get The result isn't perfect but let's end the deobfuscation exercise there. For additional information, please see the references below.

```python
enc_flag = open('flag.txt.enc', 'rb').read()
  
def decode_flag(enc_flag_str, password):
    arg433 = password
    i = 0
    while len(arg433) < len(enc_flag_str):
        arg433 = arg433 + password[i]
        i = (i + 1) % len(password)        
    return "".join([chr(ord(arg422) ^ ord(arg442)) for (arg422,arg442) in zip(enc_flag_str, arg433)])
    
flag = decode_flag(enc_flag.decode(), 'rapscallion')
print(flag)
```

**Expected:** The result isn't perfect but let's end the deobfuscation exercise there.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/bloat.py.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/bloat.py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
