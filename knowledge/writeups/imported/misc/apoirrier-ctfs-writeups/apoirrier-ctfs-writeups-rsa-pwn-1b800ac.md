# RSA PWN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1DBCFA081785B5B`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Misc/RSAPwn.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Misc/RSAPwn.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

We must train the next generation of hackers. nc challenges.tamuctf.com 8573

## Concept

Reproduce the documented solution for RSA PWN and recover the flag.

## Objective

Reproduce the documented solution for RSA PWN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

When we connect to the server, the following happens: 2 seconds is quite much for factorization, so a simple Python script should do the trick. Flag:

```python
from pwn import *

sh = remote('challenges.tamuctf.com', 8573)
print(sh.recvuntil("Press enter when you are ready."))
sh.sendline("")
print(sh.recvline())
n = int(sh.recvline())
print(n)

for i in range(3,n//2,2):
    if n % i == 0:
        s = " ".join([str(i), str(n//i)])
        sh.sendline(s.encode())
        print(s)
        break

sh.interactive()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Misc/RSAPwn.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Misc/RSAPwn.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
