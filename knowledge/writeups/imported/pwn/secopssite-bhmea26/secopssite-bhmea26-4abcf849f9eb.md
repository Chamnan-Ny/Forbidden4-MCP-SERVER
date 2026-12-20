# baiby-pwn -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D01F3CB2A1822CD9`
> Repository: secopssite/BHMEA26
> Original path: pwn/baiby-pwn.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/baiby-pwn.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** hard

## Description

A tiny binary whose only bug is an unchecked negative index (arr[i]=v). That single negative-index write reaches both GOT-adjacent data (a raw write primitive) and the stdout _IO_FILE structure (an FSOP address-leak). With libc + stack bases leaked, a setcontext chain runs open → getdents → read to list the directory and read the flag file.

## Concept

The negative index reaches GOT-adjacent data (raw write) and the _IO_2_1_stdout_ structure. Corrupting stdout's FILE fields turns a normal puts/write into an address leak (classic FSOP), giving libc; the stack base follows. Then a setcontext(0) pivot sets up register state to call the syscall chain that opens /, getdents to discover the randomly-suffixed flag filename, opens it, reads it, and writes it back over the socket. Note: our in-event solve used a GOT-hijack variant (redirect memset→open via ret2dlresolve, exfil over fd 0). That works too, but the official/cleaner path is the FSOP leak + setcontext chain above (and getdents avoids needing to hardcode the flag filename).

## Objective

Reproduce the documented solution for baiby-pwn -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y gdb python3 python3-pip && pip3 install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The binary
- Analysis
- Solution

## Tools

python, pwntools, gdb, checksec, objdump, file

## Phases

### analysis: The binary

Protections: Partial RELRO, stack canary, NX, No PIE.

```c
long arr[8];                 // No PIE, at 0x404080
long getval(){char b[8]={};read(0,b,7);return atol(b);}
int main(){ ... while(1) switch(getval()){
   case 1: { long i=getval(), v=getval(); arr[i]=v; }   // arr[i]=v, i UNCHECKED (negative OK)
   case 2: memset(arr,0,sizeof(arr));
   default: return 0; } }
```

### analysis: Analysis

The negative index reaches GOT-adjacent data (raw write) and the _IO_2_1_stdout_ structure. Corrupting stdout's FILE fields turns a normal puts/write into an address leak (classic FSOP), giving libc; the stack base follows. Then a setcontext(0) pivot sets up register state to call the syscall chain that opens /, getdents to discover the randomly-suffixed flag filename, opens it, reads it, and writes it back over the socket. Note: our in-event solve used a GOT-hijack variant (redirect memset→open

**Expected:** Fault      : unchecked negative arr[i]  -> write anywhere below/around arr
Primitives : GOT write  +  stdout FSOP address leak
Recover    : libc base + stack base
Endgame    : setcontext -> open("/") -> getdents (find /flag-*) -> open -> read -> write

### exploitation: Solution

Full automated exploit (FSOP leak + setcontext open/getdents/read, using the preserved libc): see the referenced solve.py.

```python
from pwn import *
context.binary = e = ELF("./baiby-pwn"); libc = ELF("./libc.so.6")
io = remote("tcp.flagyard.com", PORT)
ARR = 0x404080
def wr(idx, val):
    io.sendline(b"1"); io.sendline(str(idx).encode()); io.sendline(str(val & (2**64-1)).encode())

# 1) corrupt _IO_2_1_stdout_ via the negative-index write -> FSOP address leak -> libc base
# 2) leak/derive the stack base
# 3) write a setcontext frame; pivot -> open("/",...) -> getdents (locate /flag-*) ->
#    open(flag) -> read -> write(1, buf) back over the socket
io.interactive()
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `pwn/baiby-pwn.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/baiby-pwn.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
