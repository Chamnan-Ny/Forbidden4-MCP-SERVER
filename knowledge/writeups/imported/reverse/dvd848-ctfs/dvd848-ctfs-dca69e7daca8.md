# Snakes over cheese

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35408B916616E77E`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Snakes_over_cheese.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Snakes_over_cheese.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

What kind of file is this? A *.pyc file was attached.

## Concept

What kind of file is this? A *.pyc file was attached.

## Objective

Reproduce the documented solution for Snakes over cheese and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file, uncompyle6

## Phases

### exploitation: Solution:

PYC files are compiled Python. Let's decompile the file: Logic is pretty straightforward, we can recover the key with the following code: Then enter it when the script asks for it:

```bash
root@kali:/media/sf_CTFs/tamu/Snakes_over_cheese# uncompyle6 reversing2.pyc
# uncompyle6 version 3.2.5
# Python bytecode 2.7 (62211)
# Decompiled from: Python 2.7.15 (default, May  1 2018, 05:55:50)
# [GCC 7.3.0]
# Embedded file name: reversing2.py
# Compiled at: 2018-10-07 22:28:58
from datetime import datetime
Fqaa = [102, 108, 97, 103, 123, 100, 101, 99, 111, 109, 112, 105, 108, 101, 125]
XidT = [83, 117, 112, 101, 114, 83, 101, 99, 114, 101, 116, 75, 101, 121]

def main():
    print 'Clock.exe'
    input = raw_input('>: ').strip()
    kUIl = ''
    for i in XidT:
        kUIl += chr(i)

    if input == kUIl:
        alYe = ''
        for i in Fqaa:
            alYe += chr(i)

        print alYe
    else:
        print datetime.now()

if __name__ == '__main__':
    main()
# okay decompiling reversing2.pyc
```

### exploitation: Solution: (command 2)

PYC files are compiled Python. Let's decompile the file: Logic is pretty straightforward, we can recover the key with the following code: Then enter it when the script asks for it:

```python
>>> XidT = [83, 117, 112, 101, 114, 83, 101, 99, 114, 101, 116, 75, 101, 121]
>>> "".join(chr(x) for x in XidT)
'SuperSecretKey'
```

### exploitation: Solution: (command 3)

PYC files are compiled Python. Let's decompile the file: Logic is pretty straightforward, we can recover the key with the following code: Then enter it when the script asks for it:

```bash
root@kali:/media/sf_CTFs/tamu/Snakes_over_cheese# python reversing2.pyc
Clock.exe
>: SuperSecretKey
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Snakes_over_cheese.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Snakes_over_cheese.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
