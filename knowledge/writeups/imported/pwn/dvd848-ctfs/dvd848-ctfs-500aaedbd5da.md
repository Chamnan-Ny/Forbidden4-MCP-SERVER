# pwning math

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B630BBC46358D9E8`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/pwning_math.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/pwning_math.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Sometimes you would want to write a script which connects to a server and interacts with it instead of interacting by youself. There are some ways to do so, we recommend using pwntools. pwntools is a framework designed specificially for exploit development. It contains two libraries, one called pwn designed for CTFs and as such contains tools optimized for that and pwnlib which is a cleaner version of pwn designed as a normal library. pwntools is really great for developing payload and exploiting binaries but I personally use its pwnlib.tubes module more which allows for generic high-level interaction with a binary or a server in a simpler way then most libraries allow. For the documentation on the module click here and for a quick tutorial click here. Now, after you know a bit about pwntools, go ahead and 'pwn' this service: nc ctf.cs.technion.ac.il 4011

## Concept

Sometimes you would want to write a script which connects to a server and interacts with it instead of interacting by youself. There are some ways to do so, we recommend using pwntools. pwntools is a framework designed specificially for exploit development. It contains two libraries, one called pwn designed for CTFs and as such contains tools optimized for that and pwnlib which is a cleaner version of pwn designed as a normal library. pwntools is really great for developing payload and exploiting binaries but I personally use its pwnlib.tubes module more which allows for generic high-level interaction with a binary or a server in a simpler way then most libraries allow. For the documentation on the module click here and for a quick tutorial click here. Now, after you know a bit about pwntools, go ahead and 'pwn' this service: nc ctf.cs.technion.ac.il 4011

## Objective

Reproduce the documented solution for pwning math and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

Let's connect to the attached service: The service asks us to solve a simple math question and almost immediately closes. We must answer fast - using a script. The following script uses pwntools to read the math equation, evaluate it and send the response: Output: The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/technion/pwning_math# nc ctf.cs.technion.ac.il 4011
What is 24 + 298?
>
Too Slow!
```

**Expected:** root@kali:/media/sf_CTFs/technion/pwning_math# python3 solve.py
[+] Opening connection to ctf.cs.technion.ac.il on port 4011: Done
[*] Question: 243 * 450, answer: 109350
[*] Question: 438 + 363, answer: 801
[*] Question: 158 * 443, answer: 69994
[*] Question: 263 * 93, answer: 24459
[*] Question: 500 - 137, answer: 363
[*] Question: 672 - 277, answer: 395
[*] Question: 53946 / 111, answer: 486
[*] Question: 4 * 336, answer: 1344
[*] Question: 347 - 288, answer: 59
[*] Question: 160 * 218, answer: 34880
[*] Question: 17542 * 34055, answer: 597392810
[*] Question: 64498 - 35197, answer: 29301
[*] Question: 17288 - 6468, answer: 10820
[*] Question: 19044 + 28260, answer: 47304
[*] Question: 43033 + 18296, answer: 61329
[*] Question: 43582 * 33964, answer: 1480219048
[*] Question: 28572 - 4602, answer: 23970
[*] Question: 1936174002 / 39046, answer: 49587
[*] Question: 47068 + 18408, answer: 65476
[*] Question: 9709245 / 21339, answer: 455
[*] Question: 34097 + 39227, answer: 73324
[*] Qu

### exploitation: Solution (command 2)

Let's connect to the attached service: The service asks us to solve a simple math question and almost immediately closes. We must answer fast - using a script. The following script uses pwntools to read the math equation, evaluate it and send the response: Output: The flag: <REDACTED_FLAG>

```python
from pwn import *
import re

r = remote("ctf.cs.technion.ac.il", 4011)

math_exp_regex =  re.compile(r"^What is (\d+ [+\-*/] \d+)*\?$");

while(True):
    output = r.recvline().decode("ascii")
    if match := math_exp_regex.match(output):
        question = match.group(1)
        answer = str(int(eval(question)))
        log.info(f"Question: {question}, answer: {answer}")
        r.sendlineafter("> ", answer)
    elif "cstechnion" in output:
        print(output)
        break
    else:
        raise Exception(f"Unrecognized output: {output}")
```

**Expected:** root@kali:/media/sf_CTFs/technion/pwning_math# python3 solve.py
[+] Opening connection to ctf.cs.technion.ac.il on port 4011: Done
[*] Question: 243 * 450, answer: 109350
[*] Question: 438 + 363, answer: 801
[*] Question: 158 * 443, answer: 69994
[*] Question: 263 * 93, answer: 24459
[*] Question: 500 - 137, answer: 363
[*] Question: 672 - 277, answer: 395
[*] Question: 53946 / 111, answer: 486
[*] Question: 4 * 336, answer: 1344
[*] Question: 347 - 288, answer: 59
[*] Question: 160 * 218, answer: 34880
[*] Question: 17542 * 34055, answer: 597392810
[*] Question: 64498 - 35197, answer: 29301
[*] Question: 17288 - 6468, answer: 10820
[*] Question: 19044 + 28260, answer: 47304
[*] Question: 43033 + 18296, answer: 61329
[*] Question: 43582 * 33964, answer: 1480219048
[*] Question: 28572 - 4602, answer: 23970
[*] Question: 1936174002 / 39046, answer: 49587
[*] Question: 47068 + 18408, answer: 65476
[*] Question: 9709245 / 21339, answer: 455
[*] Question: 34097 + 39227, answer: 73324
[*] Qu

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/pwning_math.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/pwning_math.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
