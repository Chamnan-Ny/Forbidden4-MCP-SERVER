# pyjAil iS Mad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68D866ED30BC43D3`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Misc/pyjAil_iS_Mad/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Misc/pyjAil_iS_Mad/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

The pyjail isn't designed to pop a shell, or read a file. Just recover the redacted part of the source code. Host : misc.heroctf.fr Port : 6000 Format : <REDACTED_FLAG> Author : Log_s

## Concept

The pyjail isn't designed to pop a shell, or read a file. Just recover the redacted part of the source code. Host : misc.heroctf.fr Port : 6000 Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for pyjAil iS Mad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, pwntools, file

## Phases

### analysis: Write up

Our goal is to recover the flag() function that was redacted. Notice that flag is the only function that is loaded in the environment where the user commands are ran. It's indeed possible to execute it, not like every other functions. There is no output though. There are ways to recover a python function's code, but it requires importing a library, which is not possible here. It's howerver possible to recover the code object from a function. Here is an example: The last line is the assembly code

```python
exec(user_input, {"__builtins__": {}}, {'flag':flag})
```

**Expected:** >>> def test():
...     return 1+1
... 
>>> dir(test)
['__annotations__', '__builtins__', '__call__', '__class__', '__closure__', '__code__', '__defaults__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__get__', '__getattribute__', '__globals__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__kwdefaults__', '__le__', '__lt__', '__module__', '__name__', '__ne__', '__new__', '__qualname__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__']
>>> test.__code__.co_code
b'd\x01S\x00'
...
['0x64', '0x1', '0x7d', '0x0', '0x64', '0x2', '0x7d', '0x0', '0x64', '0x3', '0x7d', '0x0', '0x64', '0x4', '0x7d', '0x0', '0x64', '0x5', '0x7d', '0x0', '0x64', '0x6', '0x7d', '0x0', '0x64', '0x7', '0x7d', '0x0', '0x64', '0x8', '0x7d', '0x0', '0x64', '0x9', '0x7d', '0x0', '0x64', '0xa', '0x7d', '0x0', '0x64', '0xb', '0x7d', '0x0', '0x64', '0xc', '0x7d', '0x0', '0x64', '0xd', '0x7d', '0x0', '0x64', '0xe', '0x7d', '0x0', '0x64', '0xf', '0x7d', '0x0', '0x64', '0x10', '0x7d', '0x0', '0x64', '0x11', '0x7d', '0x0', '0x64', '0x0', '0x53', '0x0']
...
[*().__𝔠𝔩𝔞𝔰𝔰__.__𝔟𝔞𝔰𝔢__.__𝔰𝔲𝔟𝔠𝔩𝔞𝔰𝔰𝔢𝔰__()[81].__𝔦𝔫𝔦𝔱__.__𝔤𝔩𝔬𝔟𝔞𝔩𝔰

### analysis: Write up (command 2)

Our goal is to recover the flag() function that was redacted. Notice that flag is the only function that is loaded in the environment where the user commands are ran. It's indeed possible to execute it, not like every other functions. There is no output though. There are ways to recover a python function's code, but it requires importing a library, which is not possible here. It's howerver possible to recover the code object from a function. Here is an example: The last line is the assembly code

```bash
./pyjail.py
>> print
You thought I would print errors for u ?
>> flag
>> flag()
```

**Expected:** >>> def test():
...     return 1+1
... 
>>> dir(test)
['__annotations__', '__builtins__', '__call__', '__class__', '__closure__', '__code__', '__defaults__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__get__', '__getattribute__', '__globals__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__kwdefaults__', '__le__', '__lt__', '__module__', '__name__', '__ne__', '__new__', '__qualname__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__']
>>> test.__code__.co_code
b'd\x01S\x00'
...
['0x64', '0x1', '0x7d', '0x0', '0x64', '0x2', '0x7d', '0x0', '0x64', '0x3', '0x7d', '0x0', '0x64', '0x4', '0x7d', '0x0', '0x64', '0x5', '0x7d', '0x0', '0x64', '0x6', '0x7d', '0x0', '0x64', '0x7', '0x7d', '0x0', '0x64', '0x8', '0x7d', '0x0', '0x64', '0x9', '0x7d', '0x0', '0x64', '0xa', '0x7d', '0x0', '0x64', '0xb', '0x7d', '0x0', '0x64', '0xc', '0x7d', '0x0', '0x64', '0xd', '0x7d', '0x0', '0x64', '0xe', '0x7d', '0x0', '0x64', '0xf', '0x7d', '0x0', '0x64', '0x10', '0x7d', '0x0', '0x64', '0x11', '0x7d', '0x0', '0x64', '0x0', '0x53', '0x0']
...
[*().__𝔠𝔩𝔞𝔰𝔰__.__𝔟𝔞𝔰𝔢__.__𝔰𝔲𝔟𝔠𝔩𝔞𝔰𝔰𝔢𝔰__()[81].__𝔦𝔫𝔦𝔱__.__𝔤𝔩𝔬𝔟𝔞𝔩𝔰

### analysis: Write up (command 3)

Our goal is to recover the flag() function that was redacted. Notice that flag is the only function that is loaded in the environment where the user commands are ran. It's indeed possible to execute it, not like every other functions. There is no output though. There are ways to recover a python function's code, but it requires importing a library, which is not possible here. It's howerver possible to recover the code object from a function. Here is an example: The last line is the assembly code

```python
if flag.__code__.co_code[0]==0x64:1/0
```

**Expected:** >>> def test():
...     return 1+1
... 
>>> dir(test)
['__annotations__', '__builtins__', '__call__', '__class__', '__closure__', '__code__', '__defaults__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__get__', '__getattribute__', '__globals__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__kwdefaults__', '__le__', '__lt__', '__module__', '__name__', '__ne__', '__new__', '__qualname__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__']
>>> test.__code__.co_code
b'd\x01S\x00'
...
['0x64', '0x1', '0x7d', '0x0', '0x64', '0x2', '0x7d', '0x0', '0x64', '0x3', '0x7d', '0x0', '0x64', '0x4', '0x7d', '0x0', '0x64', '0x5', '0x7d', '0x0', '0x64', '0x6', '0x7d', '0x0', '0x64', '0x7', '0x7d', '0x0', '0x64', '0x8', '0x7d', '0x0', '0x64', '0x9', '0x7d', '0x0', '0x64', '0xa', '0x7d', '0x0', '0x64', '0xb', '0x7d', '0x0', '0x64', '0xc', '0x7d', '0x0', '0x64', '0xd', '0x7d', '0x0', '0x64', '0xe', '0x7d', '0x0', '0x64', '0xf', '0x7d', '0x0', '0x64', '0x10', '0x7d', '0x0', '0x64', '0x11', '0x7d', '0x0', '0x64', '0x0', '0x53', '0x0']
...
[*().__𝔠𝔩𝔞𝔰𝔰__.__𝔟𝔞𝔰𝔢__.__𝔰𝔲𝔟𝔠𝔩𝔞𝔰𝔰𝔢𝔰__()[81].__𝔦𝔫𝔦𝔱__.__𝔤𝔩𝔬𝔟𝔞𝔩𝔰

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Misc/pyjAil_iS_Mad/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Misc/pyjAil_iS_Mad/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
