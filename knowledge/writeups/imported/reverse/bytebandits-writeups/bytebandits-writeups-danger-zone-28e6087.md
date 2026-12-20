# Danger Zone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7094110FCDF236A7`
> Repository: ByteBandits/writeups
> Original path: tu-ctf-2018/reverse/danger-zone/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tu-ctf-2018/reverse/danger-zone/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Tu CTF 2018
**Difficulty:** 

## Description

Public tu ctf 2018 write-up for Danger Zone.

## Concept

Reproduce the documented solution for Danger Zone and recover the flag.

## Objective

Reproduce the documented solution for Danger Zone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/3 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, uncompyle6

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
vagrant@amy:~/share/Danger Zone$ uncompyle6 dangerzone.pyc
# uncompyle6 version 3.2.4
# Python bytecode 2.7 (62211)
# Decompiled from: Python 2.7.10 (default, Oct  6 2017, 22:29:07)
# [GCC 4.2.1 Compatible Apple LLVM 9.0.0 (clang-900.0.31)]
# Embedded file name: ./dangerzone.py
# Compiled at: 2018-11-22 12:44:11
import base64

def reverse(s):
    return s[::-1]

def b32decode(s):
    return base64.b32decode(s)

def reversePigLatin(s):
    return s[-1] + s[:-1]

def rot13(s):
    return s.decode('rot13')

def main():
    print 'Something Something Danger Zone'
    return '=YR2XYRGQJ6KWZENQZXGTQFGZ3XCXZUM33UOEIBJ'

if __name__ == '__main__':
    s = main()
    print s
# okay decompiling dangerzone.pyc
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import dangerzone as dz

s = dz.main()
s = dz.reverse(s)
s = dz.b32decode(s)
s = dz.reversePigLatin(s)
s = dz.rot13(s)

print s
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
vagrant@amy:~/share/Danger Zone$ python exploit.py
Something Something Danger Zone
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `tu-ctf-2018/reverse/danger-zone/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tu-ctf-2018/reverse/danger-zone/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
