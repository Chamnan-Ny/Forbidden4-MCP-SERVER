# Math Trap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62FB1947F0284E06`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Prog/Math_Trap/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/Math_Trap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

In this challenge, you have to make a few simple calculations for me, but pretty quickely. Maybe the pwntools python library will help you ? PS: control your inputs. Host : static-01.heroctf.fr 8000 Port : 8000 Format : <REDACTED_FLAG> Author : Log_s

## Concept

In this challenge, you have to make a few simple calculations for me, but pretty quickely. Maybe the pwntools python library will help you ? PS: control your inputs. Host : static-01.heroctf.fr 8000 Port : 8000 Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Math Trap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, pwntools

## Phases

### analysis: Write up

It's a basic challenge, were you have to loop and send back the result of the calculation. But there is a catch. The easisest way to do it is to use the eval() function, wich is fine in this context. But there is a trap: the last "calculation" is not a calculation, but a code snippet that shuts down you computer. This happens sometimes in CTFs, so my recommendation would be to cut the input your evaluating to reduce it to a certain amount of characters that you know is safe.

```python
from pwn import *

p = process("./chall.py")

p.recvuntil(b"?\n")

while True:
    op = p.recvuntil(b"=").decode().replace("=", "").strip()[:15] # Here we cut out everything after the 15th character
    # Add a try/execpt block to catch any errors (in case a calculation is not one)
    try:
        solution = eval(op)
        p.sendline(str(solution).encode())
    except:
        print(p.recvall().decode().strip().split("\n")[-1]) # Only keep the line with flag
        break
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Prog/Math_Trap/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Prog/Math_Trap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
