# VolgaCTF 2019 Qualifier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F2D5AB4166B27B6`
> Repository: balsn/ctf_writeup
> Original path: 20190329-volgactfqual/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190329-volgactfqual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20190329 Volgactfqual
**Difficulty:** 

## Description

It's a python extension. It use a lot SSE instructions when calculating the output. IDA doesn't decompile those SSE instructions, so I decided to reverse dynamically. The output looks like: There's some interesting property of the output: It says that the flag looks like <REDACTED_FLAG>, but it is not accurate enough to find the flag. Then I go back to look at the output, trying to figure out what it is. The program calls a imported funtion cexp -- exponential of complex number. So I group every two numbers: and the frequency is the position of that char. Running FFT on the output will recover the flag.

## Concept

It's a python extension. It use a lot SSE instructions when calculating the output. IDA doesn't decompile those SSE instructions, so I decided to reverse dynamically. The output looks like: There's some interesting property of the output: It says that the flag looks like <REDACTED_FLAG>, but it is not accurate enough to find the flag. Then I go back to look at the output, trying to figure out what it is. The program calls a imported funtion cexp -- exponential of complex number. So I group every two numbers: and the frequency is the position of that char. Running FFT on the output will recover the flag.

## Objective

Reproduce the documented solution for VolgaCTF 2019 Qualifier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PyTFM
- PyTFM (command 2)
- Jac2
- Jac2 (command 2)

## Tools

python, pwntools, file

## Phases

### analysis: PyTFM

It's a python extension. It use a lot SSE instructions when calculating the output. IDA doesn't decompile those SSE instructions, so I decided to reverse dynamically. The output looks like: There's some interesting property of the output: It says that the flag looks like <REDACTED_FLAG>, but it is not accurate enough to find the flag. Then I go back to look at the output, trying to figure out what it is. The program calls a imported funtion cexp -- exponential of complex number.

Documented artifact:
00000000008c9940 0000000000000000
2568e69da46159c0 b46da5e5efdc43c0
654018b0da1854c0 74717816b37052c0
189342d067b948c0 b1b631bae75f58c0
fcffffffffff2fc0 0000000000405bc0
76b339f91d7e30c0 299e0187fb335fc0
674018b0da185840 e4e2f02c66e14cc0
921e5604e0dd5940 a13c457f178541c0
0000000000405b40 0000000000000000
911e5604e0dd5940 a83c457f17854140
654018b0da185840 e8e2f02c66e14c40
84b339f91d7e30c0 2b9e0187fb335f40
02000000000030c0 0000000000405b40
1d9342d067b948c0 afb631bae75f5840
674018b0da1854c0 72717816b3705240
2668e69da46159c0 af6da5e5efdc4340

**Expected:** Output of '\0\0a\0...'
[ 9.70000000e+01,  0.00000000e+00]
[ 6.85893578e+01, -6.85893578e+01]
[ 5.93953698e-15, -9.70000000e+01]
[-6.85893578e+01, -6.85893578e+01]

[-9.70000000e+01,  0.00000000e+00]
[-6.85893578e+01,  6.85893578e+01]
[-5.93953698e-15,  9.70000000e+01]
[ 6.85893578e+01,  6.85893578e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 6.85893578e+01, -6.85893578e+01]
[ 5.93953698e-15, -9.70000000e+01]
[-6.85893578e+01, -6.85893578e+01]

[-9.70000000e+01,  0.00000000e+00]
[-6.85893578e+01,  6.85893578e+01]
[-5.93953698e-15,  9.70000000e+01]
[ 6.85893578e+01,  6.85893578e+01]

Output of '\0\0\0\0a\0...'
[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+00]
[-5.93953698e-15,  9.70000000e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+00]
[-5.93953698e-15,  9.70000000e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+

### analysis: PyTFM (command 2)

It's a python extension. It use a lot SSE instructions when calculating the output. IDA doesn't decompile those SSE instructions, so I decided to reverse dynamically. The output looks like: There's some interesting property of the output: It says that the flag looks like <REDACTED_FLAG>, but it is not accurate enough to find the flag. Then I go back to look at the output, trying to figure out what it is. The program calls a imported funtion cexp -- exponential of complex number.

Documented artifact:
A = transform('\0\0...A\0...\0\0')
B = transform('\0\0...\0B...\0\0')
C = transform('\0\0...AB...\0\0')
A + B == C

**Expected:** Output of '\0\0a\0...'
[ 9.70000000e+01,  0.00000000e+00]
[ 6.85893578e+01, -6.85893578e+01]
[ 5.93953698e-15, -9.70000000e+01]
[-6.85893578e+01, -6.85893578e+01]

[-9.70000000e+01,  0.00000000e+00]
[-6.85893578e+01,  6.85893578e+01]
[-5.93953698e-15,  9.70000000e+01]
[ 6.85893578e+01,  6.85893578e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 6.85893578e+01, -6.85893578e+01]
[ 5.93953698e-15, -9.70000000e+01]
[-6.85893578e+01, -6.85893578e+01]

[-9.70000000e+01,  0.00000000e+00]
[-6.85893578e+01,  6.85893578e+01]
[-5.93953698e-15,  9.70000000e+01]
[ 6.85893578e+01,  6.85893578e+01]

Output of '\0\0\0\0a\0...'
[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+00]
[-5.93953698e-15,  9.70000000e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+00]
[-5.93953698e-15,  9.70000000e+01]

[ 9.70000000e+01,  0.00000000e+00]
[ 5.93953698e-15, -9.70000000e+01]

[-9.70000000e+01,  0.00000000e+

### analysis: Jac2

Patch anti-debug at sub_401794:

```c
__int64 sub_401794()
{
  if ( getenv("LD_PRELOAD") != 0LL )
    exit(0);
  if ( ptrace(0, 0LL, 0LL, 0LL) < 0 )
    exit(0);
  return (unsigned int)(dword_6033A4++ + 1);
}
```

### analysis: Jac2 (command 2)

Patch anti-debug at sub_401794:

```python
#!/usr/bin/env python
from pwn import *
from ctypes import *
import re

# <REDACTED_FLAG>

def rol( n , c ):
    c %= 32
    n &= 0xffffffff
    r = ( ( n > ( 32 - c ) )
    return c_int( r ).value

def ror( n , c ):
    c %= 32
    n &= 0xffffffff
    r = ( n >> c ) + ( ( n > 3 ):
        func2( 2 * i , 2 * i + 1 )

s = 'yuawn777'
s = [ u32( _ ) for _ in re.findall( '....' , s ) ]
encode()

# decode
s = open( './data.jac2' ).read()
s = [ u32( _ ) for _ in re.findall( '....' , s ) ]

for i in range( len(s) >> 1 ):
    de_func2( 2 * i , 2 * i + 1 )

flag = ''.join( p32( _ ) for _ in s ).strip('\0')
print flag
```

### analysis: Horrible retelling

Just paste it in google search, and you'll find a website： https://www.ancient-origins.net/news-history-archaeology/oldest-astrolabe-0011641 Then you realize the paragraph is talking about astrolabe not telescope. <REDACTED_FLAG>

**Expected:** Scientists found the oldest telescope This tool was used by seafarers from Portuge. British researchers report that scientists explore Arabian sea bottom. There are a lot of wrecks. Last week one of the Scientist journal published an article about discovering a special device. It’s looks like big coin with a hole in its centre. Historians classed it as an oldest device of its tipe. Researchers suggest that it was used in middle ages or mayby earlier. One of the most special detail of telescope is a pattern rounds telescope. It includes a Picture of the Earth. At the turn of the Middle ages that was associated with a Portuguese king. There is only one same devise has been fond before. But researchers don’t sure about age of it. Altogether there are more tahn hundred same artifacts. New one isn’t most old. But its’s unique with its decoration. Besides in the latest Middle ages navigator sed more precise devices

### analysis: Fakegram star

Find out difference between the fake news and origin news. <REDACTED_FLAG>

**Expected:** -   theflag  
    [https://www.instagram.com/p/BvmItadA1Fw/](https://www.instagram.com/p/BvmItadA1Fw/)  
    [https://www.instagram.com/p/BveGz6Sl8A3/](https://www.instagram.com/p/BveGz6Sl8A3/)
    
-   is  
    [https://www.instagram.com/p/BvmIKXDAVr8/](https://www.instagram.com/p/BvmIKXDAVr8/)  
    [https://www.instagram.com/p/BvJex34Fe8Z/](https://www.instagram.com/p/BvJex34Fe8Z/)
    
-   we  
    [https://www.instagram.com/p/BvmIFrdAdpK/](https://www.instagram.com/p/BvmIFrdAdpK/)  
    [https://www.instagram.com/p/BvQ8FRklkAK/](https://www.instagram.com/p/BvQ8FRklkAK/)
    
-   ask  
    [https://www.instagram.com/p/BupDX8tn4DK/](https://www.instagram.com/p/BupDX8tn4DK/)  
    [https://www.instagram.com/p/BvmAIqXgZjw/](https://www.instagram.com/p/BvmAIqXgZjw/)
    
-   you  
    [https://www.instagram.com/p/ButbLhdlMXx/](https://www.instagram.com/p/ButbLhdlMXx/)  
    [https://www.instagram.com/p/BvlyqodgZvm/](https://www.instagram.com/p/BvlyqodgZvm/)
    
-   to  
    [https://w

### analysis: Shop

The challenge was putting the flag in the database. We have to use 1337 dollars to buy the flag. But the default mount was 100 dollars, we don;t have enough money. /robots.txt give us a backup file shop-1.0.0.war Download and decompile it with JD-GUI or other tools you prefer. After reading the source code, we notice the vulnerability is mass assignment reference about mass assignment:https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md And we referenc

Documented artifact:
We can easily modify `name`、`pass` and `balance`.

`shop.q.2019.volgactf.ru/profile?name=wow! such mass assignment!&Balance=123123`

Let's focus on `/buy` Request

**Expected:** Because we can easily control the `Balance`, this challenge can easy exploit by using `/buy` request.
...
But there's a interesting things in `/profile`
...
Let's give it a test!
...
Nothing happened :(

After trace the getter and setter, we notice that the real name isn't `cart` but `CartItems`.
...
Let's exploit again with `CartItems`

### analysis: Shop (command 2)

The challenge was putting the flag in the database. We have to use 1337 dollars to buy the flag. But the default mount was 100 dollars, we don;t have enough money. /robots.txt give us a backup file shop-1.0.0.war Download and decompile it with JD-GUI or other tools you prefer. After reading the source code, we notice the vulnerability is mass assignment reference about mass assignment:https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md And we referenc

Documented artifact:
`<REDACTED_FLAG>`

### Shop V2

The challenge's vulnerability is same as the v1.
But we cannot use `/buy` request anymore.

**Expected:** Because we can easily control the `Balance`, this challenge can easy exploit by using `/buy` request.
...
But there's a interesting things in `/profile`
...
Let's give it a test!
...
Nothing happened :(

After trace the getter and setter, we notice that the real name isn't `cart` but `CartItems`.
...
Let's exploit again with `CartItems`

### analysis: Shop (command 3)

The challenge was putting the flag in the database. We have to use 1337 dollars to buy the flag. But the default mount was 100 dollars, we don;t have enough money. /robots.txt give us a backup file shop-1.0.0.war Download and decompile it with JD-GUI or other tools you prefer. After reading the source code, we notice the vulnerability is mass assignment reference about mass assignment:https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Mass_Assignment_Cheat_Sheet.md And we referenc

Documented artifact:
Then you'll see the flag in your profile.

`<REDACTED_FLAG>`

## Crypto
### Beard Party
Coding challenge :D  
Google the value of Sbox, you'll find a paper of [Partition-based Trapdoor Ciphers](https://www.intechopen.com/books/partition-based-trapdoor-ciphers/partition-based-trapdoor-ciphers).
Implement the algorithm to recover the secret key.
Note:
1. I can only find a picture of secret G's table, so I wrote a OCR using SVM to convert it to numbers.
2. `u in t + V` implies `u + t in V`. Build a 1024 elements array for the existence of V, and check whether `u + t` is inside `V` would be much faster.
3. In filtering stage, maintain an array of valid plain/cipher pair's indices instead of looping through all the pairs again.
4. Generate all `2^15 * 1024` scores in parallel, than sort the scores at once instead of using priority queue.

### blind
#### Concept
This is a chal related to digital signature. we can do the following (I omit some useless things)
1. sign a

**Expected:** Because we can easily control the `Balance`, this challenge can easy exploit by using `/buy` request.
...
But there's a interesting things in `/profile`
...
Let's give it a test!
...
Nothing happened :(

After trace the getter and setter, we notice that the real name isn't `cart` but `CartItems`.
...
Let's exploit again with `CartItems`

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190329-volgactfqual/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190329-volgactfqual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
