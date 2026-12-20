# Private Local Comment (ppc)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0985ECBFE3E9B15`
> Repository: p4-team/ctf
> Original path: 2017-09-02-tokyo/ppc_plc/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/ppc_plc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2017 09 02 Tokyo
**Difficulty:** 

## Description

Here we have code: So we have only instance of the class and we need to call a private method to get the flag. This is trivial for anyone who knows python at least a little bit, or know how to use dir(). In Python there is no such thing as "private" really, the prefix only causes the interpreter to rewrite the method name to classnamemethodname so in our case Privateflag. There is still the second check, so we can't use Private in our input and we have only 24 character to use, so we can't play around with extracting the class name from object. As I mentioned, the dir() functions is useful here, it returns list of fields and methods of the objects, and in our case dir(p)[0] will return the n

## Concept

Here we have code: So we have only instance of the class and we need to call a private method to get the flag. This is trivial for anyone who knows python at least a little bit, or know how to use dir(). In Python there is no such thing as "private" really, the prefix only causes the interpreter to rewrite the method name to classnamemethodname so in our case Privateflag. There is still the second check, so we can't use Private in our input and we have only 24 character to use, so we can't play around with extracting the class name from object. As I mentioned, the dir() functions is useful here, it returns list of fields and methods of the objects, and in our case dir(p)[0] will return the n

## Objective

Reproduce the documented solution for Private Local Comment (ppc) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Private
- Local
- Comment
- Comment (command 2)

## Tools

python

## Phases

### analysis: Private

Here we have code: So we have only instance of the class and we need to call a private method to get the flag. This is trivial for anyone who knows python at least a little bit, or know how to use dir(). In Python there is no such thing as "private" really, the prefix only causes the interpreter to rewrite the method name to classnamemethodname so in our case Privateflag. There is still the second check, so we can't use Private in our input and we have only 24 character to use, so we can't play

```python
import sys
from restrict import Restrict

r = Restrict()
# r.set_timeout()

class Private:
    def __init__(self):
        pass

    def __flag(self):
        return "<REDACTED_FLAG>"

p = Private()
Private = None

d = sys.stdin.read()
assert d is not None
assert "Private" not in d, "Private found!"
d = d[:24]

r.seccomp()

print eval(d)
```

**Expected:** returns list of fields and methods of the objects, and in our case dir(p)[0] will return the name of method we want.

### analysis: Local

This time we get: This time we need to extract value of local variable defined in a function. People with some experience in refection in python will know that you can actually construct functions in the code just like any objects, and you can also decostruct them, because they are simply objects like any other. Each function has property func_code which contains details about the code of the function. There we can find co_const property, which stores list of constant used in the function, just

```python
import sys
from restrict import Restrict

r = Restrict()
# r.set_timeout()

def get_flag(x):
    flag = "<REDACTED_FLAG>"
    return x

d = sys.stdin.read()
assert d is not None
d = d[:30]

r.seccomp()

print eval(d)
```

### analysis: Comment

In the last taks we have code: and the imported comment_flag module is: The trick here is that the comment defined at the very top of the module is actually treated by python as module documentation docstring. As such it can be accessed via doc property of the module, so by sending comment_flag.doc we can recover the last flag: <REDACTED_FLAG>

```python
import sys
from restrict import Restrict

r = Restrict()
# r.set_timeout()

d = sys.stdin.read()
assert d is not None
d = d[:20]

import comment_flag
r.seccomp()

print eval(d)
```

### analysis: Comment (command 2)

In the last taks we have code: and the imported comment_flag module is: The trick here is that the comment defined at the very top of the module is actually treated by python as module documentation docstring. As such it can be accessed via doc property of the module, so by sending comment_flag.doc we can recover the last flag: <REDACTED_FLAG>

```python
'''
Welcome to unreadable area!
FLAG is <REDACTED_FLAG>
'''
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-02-tokyo/ppc_plc/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-02-tokyo/ppc_plc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
