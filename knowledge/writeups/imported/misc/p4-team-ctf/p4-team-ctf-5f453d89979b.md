# secu prim

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-281E943EEF11E437`
> Repository: p4-team/ctf
> Original path: 2016-09-09-asis-final/secu_prim/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/secu_prim/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 09 09 Asis Final
**Difficulty:** 

## Description

ENG PL After connecting to the server we get a PoW to solve, and then the task is to provide number of primes and perfect powers in given range. The ranges are rather small (less than 2000 numbers in between) so we simply iterate over the given range and use gmpy to tell us if the number if a probable prime or a perfect power: And the whole script with PoW: PL version Po połączeniu do serwera dostajemy PoW do rozwiązania a następnie zadaniem jest policzyć ile liczb pierwszych oraz doskonałych potęg jest w zadanym przedziale. Przedziały są dość małe (nie więcej niż 2000 liczb) więc po prostu iterujemy po każdej liczbie i za pomocą gmpy sprawdzamy czy liczba jest pierwsza lub czy jest doskonał

## Concept

ENG PL After connecting to the server we get a PoW to solve, and then the task is to provide number of primes and perfect powers in given range. The ranges are rather small (less than 2000 numbers in between) so we simply iterate over the given range and use gmpy to tell us if the number if a probable prime or a perfect power: And the whole script with PoW: PL version Po połączeniu do serwera dostajemy PoW do rozwiązania a następnie zadaniem jest policzyć ile liczb pierwszych oraz doskonałych potęg jest w zadanym przedziale. Przedziały są dość małe (nie więcej niż 2000 liczb) więc po prostu iterujemy po każdej liczbie i za pomocą gmpy sprawdzamy czy liczba jest pierwsza lub czy jest doskonał

## Objective

Reproduce the documented solution for secu prim and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Secu Prim (PPC, 65p)
- Secu Prim (PPC, 65p) (command 2)
- Secu Prim (PPC, 65p) (command 3)

## Tools

python, gmpy2

## Phases

### analysis: Secu Prim (PPC, 65p)

ENG PL After connecting to the server we get a PoW to solve, and then the task is to provide number of primes and perfect powers in given range. The ranges are rather small (less than 2000 numbers in between) so we simply iterate over the given range and use gmpy to tell us if the number if a probable prime or a perfect power: And the whole script with PoW: PL version Po połączeniu do serwera dostajemy PoW do rozwiązania a następnie zadaniem jest policzyć ile liczb pierwszych oraz doskonałych po

```python
def solve_task(start, end):
    print("Range size = " + str(end - start))
    counter = 0
    for i in range(start, end + 1):
        if gmpy2.is_prime(i):
            counter += 1
        elif gmpy2.is_power(i):
            counter += 1
    print("Counted " + str(counter))
    return counter
```

### analysis: Secu Prim (PPC, 65p) (command 2)

ENG PL After connecting to the server we get a PoW to solve, and then the task is to provide number of primes and perfect powers in given range. The ranges are rather small (less than 2000 numbers in between) so we simply iterate over the given range and use gmpy to tell us if the number if a probable prime or a perfect power: And the whole script with PoW: PL version Po połączeniu do serwera dostajemy PoW do rozwiązania a następnie zadaniem jest policzyć ile liczb pierwszych oraz doskonałych po

```python
import hashlib
import re
import socket

import itertools
import string
import gmpy2

def recvuntil(s, tails):
    data = ""
    while True:
        for tail in tails:
            if tail in data:
                return data
        data += s.recv(1)

def proof_of_work(s):
    data = recvuntil(s, ["Enter X:"])
    x_suffix, hash_prefix = re.findall("X \+ \"(.*)\"\)\.hexdigest\(\) = \"(.*)\.\.\.\"", data)[0]
    len = int(re.findall("\|X\| = (.*)", data)[0])
    print(data)
    print(x_suffix, hash_prefix, len)
    for x in itertools.product(string.ascii_letters + string.digits, repeat=len):
        c = "".join(list(x))
        h = hashlib.sha256(c + x_suffix).hexdigest()
        if h.startswith(hash_prefix):
            return c

def get_task(s):
    sentence = recvuntil(s, ["that: "])
    sentence += recvuntil(s, ["\n"])
    return sentence

def solve_task(start, end):
    print("Range size = " + str(end - start))
    counter = 0
    for i in range(start, end + 1):
        if gmpy2.is_prime(i):
            counter += 1
        elif gmpy2.is_power(i):
            counter += 1
    print("Counted " + str(counter))
    return counter

def main():
    url = "secuprim.asis-ctf.ir"
    port = 42738
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    x = proof_of_work(s)
    print(x)
    s.sendall(x + "\n")
    data = recvuntil(s, "---\n")
    print(data)
    while True:
        data = recvuntil(s, ["like n such", "corret!", "}"])
        print(data)
        if "ASIS" in data:
            print(data)
        if "corret" in data:
            print("failed")
            break
        else:
            task = get_task(s)
            print(task)
            b, e = re.findall("that: (\d+) <= n <= (\d+)", task)[0]
            start = int(b)
            end = int(e)
            counter = solve_task(start, end)
            s.sendall(str(counter) + "\n")

main()
```

### analysis: Secu Prim (PPC, 65p) (command 3)

ENG PL After connecting to the server we get a PoW to solve, and then the task is to provide number of primes and perfect powers in given range. The ranges are rather small (less than 2000 numbers in between) so we simply iterate over the given range and use gmpy to tell us if the number if a probable prime or a perfect power: And the whole script with PoW: PL version Po połączeniu do serwera dostajemy PoW do rozwiązania a następnie zadaniem jest policzyć ile liczb pierwszych oraz doskonałych po

```python
def solve_task(start, end):
    print("Range size = " + str(end - start))
    counter = 0
    for i in range(start, end + 1):
        if gmpy2.is_prime(i):
            counter += 1
        elif gmpy2.is_power(i):
            counter += 1
    print("Counted " + str(counter))
    return counter
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-09-asis-final/secu_prim/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/secu_prim/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
