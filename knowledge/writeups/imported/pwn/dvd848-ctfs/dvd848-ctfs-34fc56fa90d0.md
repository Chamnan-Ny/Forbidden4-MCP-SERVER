# TimeWarp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1865E6DC2CD600A`
> Repository: Dvd848/CTFs
> Original path: 2019_SunshineCTF/TimeWarp.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/TimeWarp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2019 SunshineCTF
**Difficulty:** 

## Description

Oh no! A t3mp0ral anoma1y has di5rup7ed the timeline! Y0u'll have to 4nswer the qu3stion5 before we ask them!

## Concept

Oh no! A t3mp0ral anoma1y has di5rup7ed the timeline! Y0u'll have to 4nswer the qu3stion5 before we ask them!

## Objective

Reproduce the documented solution for TimeWarp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

We connect to the service and get the following output: If we guess a number, we get the correct number as output: We can use that to proceed by opening a new session: At first I tried the following pwntools script, but it was too slow: The following bash script did the trick: Output:

```bash
root@kali:/media/sf_CTFs/sunshine/TimeWarp# nc archive.sunshinectf.org 19004
I'm going to give you some numbers between 0 and 999.
Repeat them back to me in 30 seconds or less!
1
39
G3tting c0lder!
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/TimeWarp# nc archive.sunshinectf.org 19004
I'm going to give you some numbers between 0 and 999.
Repeat them back to me in 30 seconds or less!

### exploitation: Solution (command 2)

We connect to the service and get the following output: If we guess a number, we get the correct number as output: We can use that to proceed by opening a new session: At first I tried the following pwntools script, but it was too slow: The following bash script did the trick: Output:

```bash
root@kali:/media/sf_CTFs/sunshine/TimeWarp# nc archive.sunshinectf.org 19004
I'm going to give you some numbers between 0 and 999.
Repeat them back to me in 30 seconds or less!
39
39
Icr3dible!
1
61
00f, th4t can't b3 g00d!
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/TimeWarp# nc archive.sunshinectf.org 19004
I'm going to give you some numbers between 0 and 999.
Repeat them back to me in 30 seconds or less!

### exploitation: Solution (command 3)

We connect to the service and get the following output: If we guess a number, we get the correct number as output: We can use that to proceed by opening a new session: At first I tried the following pwntools script, but it was too slow: The following bash script did the trick: Output:

```python
from pwn import *
import time

def get_next_number(num_list):
    log.info("Starting to send new list of length {}".format(len(num_list)))
    with context.local(log_level='DEBUG'):
        r = remote("archive.sunshinectf.org", 19004)
        r.recvuntil("Repeat them back to me in 30 seconds or less!\n")
        for n in num_list:
            log.info("Sending {}".format(n))
            r.sendline(n)
            out = r.recvline()
            out += r.recvline()
            if "sun{" in out:
                print out
                return None
        r.sendline("1000")
        new_num = r.recvline()
        r.recvall()
        return new_num.rstrip()

num_list = []
while True:
    new_num = get_next_number(num_list)
    if new_num is None:
        break
    num_list.append(new_num)
    print num_list
    time.sleep(0.3)
```

**Expected:** root@kali:/media/sf_CTFs/sunshine/TimeWarp# nc archive.sunshinectf.org 19004
I'm going to give you some numbers between 0 and 999.
Repeat them back to me in 30 seconds or less!

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_SunshineCTF/TimeWarp.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/TimeWarp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
