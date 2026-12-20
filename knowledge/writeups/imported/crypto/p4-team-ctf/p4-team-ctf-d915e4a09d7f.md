# My simple cipher (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC9D64D28018583D`
> Repository: p4-team/ctf
> Original path: 2017-09-02-tokyo/crypto_simple/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_simple/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 09 02 Tokyo
**Difficulty:** 

## Description

Public 2017 09 02 tokyo write-up for My simple cipher (crypto).

## Concept

Public 2017 09 02 tokyo write-up for My simple cipher (crypto).

## Objective

Reproduce the documented solution for My simple cipher (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import sys
import random

key = sys.argv[1]
flag = '**CENSORED**'

assert len(key) == 13
assert max([ord(char) for char in key]) < 128
assert max([ord(char) for char in flag]) < 128

message = flag + "|" + key

encrypted = chr(random.randint(0, 128))

for i in range(0, len(message)):
  encrypted += chr((ord(message[i]) + ord(key[i % len(key)]) + ord(encrypted[i])) % 128)

print(encrypted.encode('hex'))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def read_data():
    return "7c153a474b6a2d3f7d3f7328703e6c2d243a083e2e773c45547748667c1511333f4f745e".decode("hex")

def decryptor():
    data = read_data()
    s = z3.Solver()
    flag = [z3.Int("flag_" + str(i)) for i in range(len(data) - 15)]
    key = [z3.Int("key_" + str(i)) for i in range(13)]
    pipe = z3.Int("pipe")
    s.add(pipe == ord("|"))
    for var in flag:
        s.add(var = 0)
    for i, c in enumerate("<REDACTED_FLAG>"):
        s.add(flag[i] == ord(c))
    for var in key:
        s.add(var = 0)
    message = flag + [pipe] + key
    for i in range(1, len(data)):
        index = i - 1
        byte = ord(data[i])
        s.add((message[index] + key[index % 13] + ord(data[index])) % 128 == byte)
    print(s.check())
    print(s.model())
    print("".join([chr(int(str(s.model()[var]))) for var in message]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-02-tokyo/crypto_simple/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/crypto_simple/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
