# script me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA845A60DF6DD984`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/script me.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/script%20me.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you understand the language and answer the questions to retrieve the flag?

## Concept

Can you understand the language and answer the questions to retrieve the flag?

## Objective

Reproduce the documented solution for script me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution:

Let's connect to the server: Seems pretty simple from the examples, but after the warmup come much more complicated and non-trivial equations. It took endless trials, but eventually what matters is the max "depth" of each element - deeper elements are "stronger". The script: The output: The flag: <REDACTED_FLAG>

Documented artifact:
root@kali:/media/sf_CTFs/pico/script_me# nc 2018shell3.picoctf.com 7866
Rules:
() + () = ()()                                      => [combine]
((())) + () = ((())())                              => [absorb-right]
() + ((())) = (()(()))                              => [absorb-left]
(())(()) + () = (())(()())                          => [combined-absorb-right]
() + (())(()) = (()())(())                          => [combined-absorb-left]
(())(()) + ((())) = ((())(())(()))                  => [absorb-combined-right]
((())) + (())(()) = ((())(())(()))                  => [absorb-combined-left]
() + (()) + ((())) = (()()) + ((())) = ((()())(())) => [left-associative]

Example:
(()) + () = () + (()) = (()())

Let's start with a warmup.
()() + (()()) = ???

>

**Expected:** [x] Opening connection to 2018shell3.picoctf.com on port 7866
[x] Opening connection to 2018shell3.picoctf.com on port 7866: Trying {target_ip}
[+] Opening connection to 2018shell3.picoctf.com on port 7866: Done
[*] Received:
    (()()) + ((())()) = ???
[*] Handling elements 1+2 out of 2
[*] Depth1: 2, Depth2: 3
[*] New element:
    ((()())(())())
[*] Responded: 
    ((()())(())())
[*] Received:
    () + (()(())) + (()) = ???
[*] Handling elements 1+2 out of 3
[*] Depth1: 1, Depth2: 3
[*] New element:
    (()()(()))
[*] Handling elements 1+2 out of 2
[*] Depth1: 3, Depth2: 2
[*] New element:
    (()()(())(()))
[*] Responded: 
    (()()(())(()))
[*] Received:
    (()) + (()()) + (()()) + ((())()) + ()()() = ???
[*] Handling elements 1+2 out of 5
[*] Depth1: 2, Depth2: 2
[*] New element:
    (())(()())
[*] Handling elements 1+2 out of 4
[*] Depth1: 2, Depth2: 2
[*] New element:
    (())(()())(()())
[*] Handling elements 1+2 out of 3
[*] Depth1: 2, Depth2: 3
[*] New element:
    ((())(()

### exploitation: Solution: (command 2)

Let's connect to the server: Seems pretty simple from the examples, but after the warmup come much more complicated and non-trivial equations. It took endless trials, but eventually what matters is the max "depth" of each element - deeper elements are "stronger". The script: The output: The flag: <REDACTED_FLAG>

```python
from pwn import *

def get_depth(group):
    current_depth = 0
    max_depth = 0
    for c in group:
        if c == '(':
            current_depth += 1
            max_depth = max(current_depth, max_depth)
        elif c == ')':
            current_depth -= 1
    return max_depth

def solve(s):
    s = s.replace(" = ???", "").strip()
    groups = s.split(" + ")
    while len(groups) > 1:
        log.info("Handling elements 1+2 out of {}".format(len(groups)))
        group1 = groups.pop(0)
        group2 = groups.pop(0)
        #print "{}, {}".format(group1, group2)

        d1 = get_depth(group1)
        d2 = get_depth(group2)
        log.info("Depth1: {}, Depth2: {}".format(d1, d2))

        if d1 > d2:
            new_group = group1[:-1] + group2 + ')'
        elif d2 > d1:
            new_group = '(' + group1 + group2[1:]
        else:
            new_group = group1 + group2

        groups.insert(0, new_group)
        log.info("New element:\n{}".format(new_group))

    return groups[0]

r = remote("2018shell3.picoctf.com", 7866)
r.recvuntil("warmup.")
while True:
    line = r.recvline_contains(["???", "pico"])
    log.info("Received:\n{}".format(line))
    if "pico" in line:
        break
    r.recvuntil("> ")
    answer = solve(line)
    log.info("Responded: \n{}".format(answer))
    r.sendline(answer)
    line = r.recvline()
    if not "Correct!" in line:
        print r.recvall()
        break
```

**Expected:** [x] Opening connection to 2018shell3.picoctf.com on port 7866
[x] Opening connection to 2018shell3.picoctf.com on port 7866: Trying {target_ip}
[+] Opening connection to 2018shell3.picoctf.com on port 7866: Done
[*] Received:
    (()()) + ((())()) = ???
[*] Handling elements 1+2 out of 2
[*] Depth1: 2, Depth2: 3
[*] New element:
    ((()())(())())
[*] Responded: 
    ((()())(())())
[*] Received:
    () + (()(())) + (()) = ???
[*] Handling elements 1+2 out of 3
[*] Depth1: 1, Depth2: 3
[*] New element:
    (()()(()))
[*] Handling elements 1+2 out of 2
[*] Depth1: 3, Depth2: 2
[*] New element:
    (()()(())(()))
[*] Responded: 
    (()()(())(()))
[*] Received:
    (()) + (()()) + (()()) + ((())()) + ()()() = ???
[*] Handling elements 1+2 out of 5
[*] Depth1: 2, Depth2: 2
[*] New element:
    (())(()())
[*] Handling elements 1+2 out of 4
[*] Depth1: 2, Depth2: 2
[*] New element:
    (())(()())(()())
[*] Handling elements 1+2 out of 3
[*] Depth1: 2, Depth2: 3
[*] New element:
    ((())(()

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/script me.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/script%20me.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
