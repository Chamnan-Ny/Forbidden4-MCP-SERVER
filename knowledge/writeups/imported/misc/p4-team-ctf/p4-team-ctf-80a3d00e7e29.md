# Prime (ppc 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06FEBACB1487A187`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/prime/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/prime/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for Prime (ppc 100).

## Concept

Public 2016 11 17 qiwi 2016 write-up for Prime (ppc 100).

## Objective

Reproduce the documented solution for Prime (ppc 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import codecs
import os
from gmpy2 import is_prime

def main():
    basedir = "/tmp/encrypted"
    result = ""
    for filename in os.listdir(basedir):
        if is_prime(int(filename)):
            with codecs.open(basedir + "/" + filename, "r") as input_file:
                data = input_file.read()[:-1]
                result += data
    print('result', result)

main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs
import os
from gmpy2 import is_prime

def main():
    basedir = "/tmp/encrypted"
    result = ""
    for filename in os.listdir(basedir):
        if is_prime(int(filename)):
            with codecs.open(basedir + "/" + filename, "r") as input_file:
                data = input_file.read()[:-1]
                result += data
    print('result', result)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/prime/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/prime/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
