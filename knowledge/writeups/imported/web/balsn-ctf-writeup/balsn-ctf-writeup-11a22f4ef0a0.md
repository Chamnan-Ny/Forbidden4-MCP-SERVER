# 0CTF/TCTF 2021 Finals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B37A46223F9353B2`
> Repository: balsn/ctf_writeup
> Original path: 20210925-0ctf_tctf2021finals/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210925-0ctf_tctf2021finals/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 20210925 0 CTF TCTF 2021 Finals
**Difficulty:** 

## Description

This is a challenge which use python ast module generate JIT(64 bit), however, author modified code with the origin ast module, and give us the diff result:patch.diff.We could find out that the challenge mmap a executable section, and put the JIT binary inside for execution.

## Concept

This is a challenge which use python ast module generate JIT(64 bit), however, author modified code with the origin ast module, and give us the diff result:patch.diff.We could find out that the challenge mmap a executable section, and put the JIT binary inside for execution.

## Objective

Reproduce the documented solution for 0CTF/TCTF 2021 Finals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- BUG
- BUG (command 2)
- BUG (command 3)

## Tools

python, pwntools

## Phases

### analysis: BUG

After inspecting codes and several try and error, we find out that there exisit problem in the function for generate functiondef, below is the reference. def visit_FunctionDef(self, node): assert self.func is None, 'nested functions not supported' assert node.args.vararg is None, '*args not supported' assert not node.args.kwonlyargs, 'keyword-only args not supported' assert not node.args.kwarg, 'keyword args not supported' self.func = node.name self.label_num = 1 self.locals = {a.arg: i for i, a

Documented artifact:
In line 9, we could find out that it didn't check if the function's parameter is matched with the argument before putting parameters into `self.locals`. This would cause **arbitrary read/write in stack** when using some statement like assignment or arithmetic operation.

#### Arbitrary read/write in stack to hijack RIP
With the arbitrary read/write in stack problem we could hijack RIP now !
The code below is an example:

**Expected:** we could imagine the stack diagram when execute to test1()
...
shellcode execution flow :
...
Finally, exploit script:
...
genexpr() generate grammer of expression
EX:
...
genstmt() generate grammer of statement
EX:

### analysis: BUG (command 2)

After inspecting codes and several try and error, we find out that there exisit problem in the function for generate functiondef, below is the reference. def visit_FunctionDef(self, node): assert self.func is None, 'nested functions not supported' assert node.args.vararg is None, '*args not supported' assert not node.args.kwonlyargs, 'keyword-only args not supported' assert not node.args.kwarg, 'keyword args not supported' self.func = node.name self.label_num = 1 self.locals = {a.arg: i for i, a

Documented artifact:
#### JOP
Now, we could hijack rip, so it's time to write some shellcode...
We decide to use **Assignment** to write shellcode.
So there existed a constraint that **instruction must be lower than 4 bytes**
Finally we had the following gadget.

**Expected:** we could imagine the stack diagram when execute to test1()
...
shellcode execution flow :
...
Finally, exploit script:
...
genexpr() generate grammer of expression
EX:
...
genstmt() generate grammer of statement
EX:

### analysis: BUG (command 3)

After inspecting codes and several try and error, we find out that there exisit problem in the function for generate functiondef, below is the reference. def visit_FunctionDef(self, node): assert self.func is None, 'nested functions not supported' assert node.args.vararg is None, '*args not supported' assert not node.args.kwonlyargs, 'keyword-only args not supported' assert not node.args.kwarg, 'keyword args not supported' self.func = node.name self.label_num = 1 self.locals = {a.arg: i for i, a

Documented artifact:
## Misc

### how to generate

#### INTRO

This is a challenge which use python lark module to generate random grammer.
This is the code for generating grammer:

**Expected:** we could imagine the stack diagram when execute to test1()
...
shellcode execution flow :
...
Finally, exploit script:
...
genexpr() generate grammer of expression
EX:
...
genstmt() generate grammer of statement
EX:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20210925-0ctf_tctf2021finals/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210925-0ctf_tctf2021finals/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
