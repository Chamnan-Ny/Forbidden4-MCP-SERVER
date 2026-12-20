# n00bzCTF-2024

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5E2670F809B3C75`
> Repository: V3innn/ctf-writeups
> Original path: n00bzCTF-2024/Programming-Numbers_2/README.md
> Source: https://github.com/V3innn/ctf-writeups/blob/2c58e3f6450274631e5d4b21e033d7d385a35f78/n00bzCTF-2024/Programming-Numbers_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** N 00 BzCTF 2024
**Difficulty:** 

## Description

Let's see if you can do more than just counting... (Part 1 was in n00bzCTF 2023. There are no attachments. Note: There are only 3 different types of questions. Author: NoobMaster It's a programming-crypto challenge without any attachments provided, only an instance. The challenge tells us that there are only three different types of questions and and these are: 1) The greatest common divisor of 2 numbers 2) The least common multiple of 2 numbers 3) And the greatest prime factor We interact with the instance to see how the challenge look like and we got this: We must give the correct answer of the above 3 math questions to get the flag. Of course, it it would take a very long time to calculate the numbers manually, so we'll write a script that will do it for us. With a little search on the internet we found an application of the algorithms we need to calculate the numbers. We changed them

## Concept

Let's see if you can do more than just counting... (Part 1 was in n00bzCTF 2023. There are no attachments. Note: There are only 3 different types of questions. Author: NoobMaster It's a programming-crypto challenge without any attachments provided, only an instance. The challenge tells us that there are only three different types of questions and and these are: 1) The greatest common divisor of 2 numbers 2) The least common multiple of 2 numbers 3) And the greatest prime factor We interact with the instance to see how the challenge look like and we got this: We must give the correct answer of the above 3 math questions to get the flag. Of course, it it would take a very long time to calculate the numbers manually, so we'll write a script that will do it for us. With a little search on the internet we found an application of the algorithms we need to calculate the numbers. We changed them

## Objective

Reproduce the documented solution for n00bzCTF-2024 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Challenge's Description
- Challenge's Description (command 2)

## Tools

netcat, python, pwntools

## Phases

### analysis: Challenge's Description

Let's see if you can do more than just counting... (Part 1 was in n00bzCTF 2023. There are no attachments. Note: There are only 3 different types of questions. Author: NoobMaster It's a programming-crypto challenge without any attachments provided, only an instance. The challenge tells us that there are only three different types of questions and and these are: 1) The greatest common divisor of 2 numbers 2) The least common multiple of 2 numbers 3) And the greatest prime factor We interact with

```bash
┌──(vein㉿vein)-[~/sec/n00bzCTF2024/programming-Numbers_2]
└─$ nc challs.n00bzunit3d.xyz 10356
Welcome to Numbers 2! Time to step up the game...
Current round: 1 of 100
Give me the greatest common divisor of 111 and 157:
```

**Expected:** ┌──(vein㉿vein)-[~/sec/n00bzCTF2024/programming-Numbers_2]
└─$ ./solve.py
[+] Opening connection to challs.n00bzunit3d.xyz on port 10003: Done
  r.sendline(str(solve))
[+] Receiving all data: Done (82B)
[*] Closed connection to challs.n00bzunit3d.xyz port 10003
b" Correct!\nGood job! Here's your flag: <REDACTED_FLAG>\n\n"

### analysis: Challenge's Description (command 2)

Let's see if you can do more than just counting... (Part 1 was in n00bzCTF 2023. There are no attachments. Note: There are only 3 different types of questions. Author: NoobMaster It's a programming-crypto challenge without any attachments provided, only an instance. The challenge tells us that there are only three different types of questions and and these are: 1) The greatest common divisor of 2 numbers 2) The least common multiple of 2 numbers 3) And the greatest prime factor We interact with

```python
#!/usr/bin/env python3
from pwn import *
import math

r = remote('challs.n00bzunit3d.xyz', 10003)

#context.log_level = 'debug'

def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)

def greatest_prime_factor(n):
    prime_factor = -1
    while n % 2 == 0:
        prime_factor = 2
        n //= 2
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            prime_factor = i
            n //= i
    if n > 2:
        prime_factor = n
    return prime_factor

for i in range(1, 101):
    r.recvuntil(b'of 100\n')
    response = r.recvuntil(b':').decode()

    if 'greatest common divisor' in response:
        part = response.split('of ')[1]
        x_str, y_str = part.split(' and ')
        x = int(x_str)
        y = int(y_str.strip(':'))
        solve = math.gcd(x, y)
        r.sendline(str(solve))
        if i == 100:
            print(r.recvall())

    elif 'least common multiple' in response:
        part = response.split('of ')[1]
        x_str, y_str = part.split(' and ')
        x = int(x_str)
        y = int(y_str.strip(':'))
        solve = lcm(x, y)
        r.sendline(str(solve))
        if i == 100:
            print(r.recvall())

    elif 'greatest prime factor' in response:
        x_str = response.split('of ')[1].strip(':')
        x = int(x_str)
        solve = greatest_prime_factor(x)
        r.sendline(str(solve))
        if i == 100:
            print(r.recvall())
```

**Expected:** ┌──(vein㉿vein)-[~/sec/n00bzCTF2024/programming-Numbers_2]
└─$ ./solve.py
[+] Opening connection to challs.n00bzunit3d.xyz on port 10003: Done
  r.sendline(str(solve))
[+] Receiving all data: Done (82B)
[*] Closed connection to challs.n00bzunit3d.xyz port 10003
b" Correct!\nGood job! Here's your flag: <REDACTED_FLAG>\n\n"

## Source

- Repository: `V3innn/ctf-writeups`
- Path: `n00bzCTF-2024/Programming-Numbers_2/README.md`
- Commit: `2c58e3f6450274631e5d4b21e033d7d385a35f78`
- URL: https://github.com/V3innn/ctf-writeups/blob/2c58e3f6450274631e5d4b21e033d7d385a35f78/n00bzCTF-2024/Programming-Numbers_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
