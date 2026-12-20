# Real World CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFCA2E31C396C4B8`
> Repository: balsn/ctf_writeup
> Original path: 20220121-realworldctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20220121-realworldctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 20220121 Realworldctf
**Difficulty:** 

## Description

from pwn import * Util opcodeTable = {'nop':(0,0), 'add':(1,0), 'sub':(2,0), 'mul':(3,0), 'lt':(4,0), 'eq':(5,0), 'jmp':(6,1), 'jeq':(7,1), 'jne':(8,1), 'push':(9,1), 'load':(10,1), 'gload':(11,1), 'store':(12,1), 'gstore':(13,1), 'print':(14,0), 'pop':(15,0), 'call':(16,3), 'ret':(17,0), 'hlt':(18,0)} def Vasm(code): code = code.split('\n') TAG = {} TORESOLVE = {} bcode = b'' for line in code: cmt = line.find('//') if cmt!=-1: line = line[:line.find('//')] line = line.strip() if line=='': continue line = line.split(' ') opcode = line[0].strip() if opcode[-1]==':': TAG[opcode[:-1]] = len(bcode)//4 continue if opcode not in opcodeTable: print(f'invalid opcode {opcode}') exit() bcode+=p32(opco

## Concept

from pwn import * Util opcodeTable = {'nop':(0,0), 'add':(1,0), 'sub':(2,0), 'mul':(3,0), 'lt':(4,0), 'eq':(5,0), 'jmp':(6,1), 'jeq':(7,1), 'jne':(8,1), 'push':(9,1), 'load':(10,1), 'gload':(11,1), 'store':(12,1), 'gstore':(13,1), 'print':(14,0), 'pop':(15,0), 'call':(16,3), 'ret':(17,0), 'hlt':(18,0)} def Vasm(code): code = code.split('\n') TAG = {} TORESOLVE = {} bcode = b'' for line in code: cmt = line.find('//') if cmt!=-1: line = line[:line.find('//')] line = line.strip() if line=='': continue line = line.split(' ') opcode = line[0].strip() if opcode[-1]==':': TAG[opcode[:-1]] = len(bcode)//4 continue if opcode not in opcodeTable: print(f'invalid opcode {opcode}') exit() bcode+=p32(opco

## Objective

Reproduce the documented solution for Real World CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- svme
- svme (command 2)
- svme (command 3)

## Tools

curl, python, pwntools, pycryptodome

## Phases

### analysis: svme

from pwn import * Util opcodeTable = {'nop':(0,0), 'add':(1,0), 'sub':(2,0), 'mul':(3,0), 'lt':(4,0), 'eq':(5,0), 'jmp':(6,1), 'jeq':(7,1), 'jne':(8,1), 'push':(9,1), 'load':(10,1), 'gload':(11,1), 'store':(12,1), 'gstore':(13,1), 'print':(14,0), 'pop':(15,0), 'call':(16,3), 'ret':(17,0), 'hlt':(18,0)} def Vasm(code): code = code.split('\n') TAG = {} TORESOLVE = {} bcode = b'' for line in code: cmt = line.find('//') if cmt!=-1: line = line[:line.find('//')] line = line.strip() if line=='': conti

**Expected:** ### QLaaS
...
### Who Moved My Block
...
## web
### hack into skynet
...
Then trigger the script

### analysis: svme (command 2)

from pwn import * Util opcodeTable = {'nop':(0,0), 'add':(1,0), 'sub':(2,0), 'mul':(3,0), 'lt':(4,0), 'eq':(5,0), 'jmp':(6,1), 'jeq':(7,1), 'jne':(8,1), 'push':(9,1), 'load':(10,1), 'gload':(11,1), 'store':(12,1), 'gstore':(13,1), 'print':(14,0), 'pop':(15,0), 'call':(16,3), 'ret':(17,0), 'hlt':(18,0)} def Vasm(code): code = code.split('\n') TAG = {} TORESOLVE = {} bcode = b'' for line in code: cmt = line.find('//') if cmt!=-1: line = line[:line.find('//')] line = line.strip() if line=='': conti

Documented artifact:
=> `<REDACTED_FLAG>`

### API6

**Expected:** ### QLaaS
...
### Who Moved My Block
...
## web
### hack into skynet
...
Then trigger the script

### analysis: svme (command 3)

from pwn import * Util opcodeTable = {'nop':(0,0), 'add':(1,0), 'sub':(2,0), 'mul':(3,0), 'lt':(4,0), 'eq':(5,0), 'jmp':(6,1), 'jeq':(7,1), 'jne':(8,1), 'push':(9,1), 'load':(10,1), 'gload':(11,1), 'store':(12,1), 'gstore':(13,1), 'print':(14,0), 'pop':(15,0), 'call':(16,3), 'ret':(17,0), 'hlt':(18,0)} def Vasm(code): code = code.split('\n') TAG = {} TORESOLVE = {} bcode = b'' for line in code: cmt = line.find('//') if cmt!=-1: line = line[:line.find('//')] line = line.strip() if line=='': conti

Documented artifact:
=>`<REDACTED_FLAG>`

## crypto(currency)

### Tresure Hunter

**Expected:** ### QLaaS
...
### Who Moved My Block
...
## web
### hack into skynet
...
Then trigger the script

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20220121-realworldctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20220121-realworldctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
