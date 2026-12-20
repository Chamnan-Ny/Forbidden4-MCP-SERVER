# pwntools intro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43A47EB1386B39F6`
> Repository: guyinatuxedo/nightmare
> Original path: modules/02-intro_tooling/pwntools/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/02-intro_tooling/pwntools/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

It's fairly simple process. The installation process is pretty much just using pip: If you have any problems, google will help a lot.

## Concept

It's fairly simple process. The installation process is pretty much just using pip: If you have any problems, google will help a lot.

## Objective

Reproduce the documented solution for pwntools intro and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Using it
- Using it (command 2)
- Using it (command 3)

## Tools

python, pwntools, gdb

## Phases

### analysis: Installation

It's fairly simple process. The installation process is pretty much just using pip: If you have any problems, google will help a lot.

```bash
sudo pip install pwn
```

### analysis: Using it

So this is going to be an explanation on how you do various things with pwntools. It will only cover a small bit of functionality. If we want to import it into python: Now one thing that pwntools does for us, is it has some nice piping functionality which helps with IO. If we want to connect to the server at github.com (if you have an IP address, just swap out the dns name with the IP address) on port 9000 via tcp: If you want to run a target binary: If you want to attach the gdb debugger to a p

Documented artifact:
target = remote("github.com", 9000)

**Expected:** from pwn import *
...
target.send(x)
...
target.sendline(x)
...
print target.recvline()
...
print target.recvuntil("out")
...
p64(x)
...
p32(x)
...
u64(x)
...
u32(x)
...
target.interactive()

### analysis: Using it (command 2)

So this is going to be an explanation on how you do various things with pwntools. It will only cover a small bit of functionality. If we want to import it into python: Now one thing that pwntools does for us, is it has some nice piping functionality which helps with IO. If we want to connect to the server at github.com (if you have an IP address, just swap out the dns name with the IP address) on port 9000 via tcp: If you want to run a target binary: If you want to attach the gdb debugger to a p

Documented artifact:
target = process("./challenge")

**Expected:** from pwn import *
...
target.send(x)
...
target.sendline(x)
...
print target.recvline()
...
print target.recvuntil("out")
...
p64(x)
...
p32(x)
...
u64(x)
...
u32(x)
...
target.interactive()

### analysis: Using it (command 3)

So this is going to be an explanation on how you do various things with pwntools. It will only cover a small bit of functionality. If we want to import it into python: Now one thing that pwntools does for us, is it has some nice piping functionality which helps with IO. If we want to connect to the server at github.com (if you have an IP address, just swap out the dns name with the IP address) on port 9000 via tcp: If you want to run a target binary: If you want to attach the gdb debugger to a p

```bash
gdb.attach(target)
```

**Expected:** from pwn import *
...
target.send(x)
...
target.sendline(x)
...
print target.recvline()
...
print target.recvuntil("out")
...
p64(x)
...
p32(x)
...
u64(x)
...
u32(x)
...
target.interactive()

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/02-intro_tooling/pwntools/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/02-intro_tooling/pwntools/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
