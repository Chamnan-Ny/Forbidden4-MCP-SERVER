# quackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6BD987DC714091F`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/quackme.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/quackme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you deal with the Duck Web? Get us the flag from this program. A binary was attached.

## Concept

Can you deal with the Duck Web? Get us the flag from this program. A binary was attached.

## Objective

Reproduce the documented solution for quackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file, radare2

## Phases

### exploitation: Solution:

Let's run the supplied binary: Not to much to work with. The next step is launching a disassembler: The magic seems to happen in sym.do_magic, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just read the input, calculate it's length and allocate a new buffer. Assuming the allocation was successful, we jump to the [gd] block: Renaming: Here we memset the buffer and initialize some helper variables. What

```bash
root@kali:/media/sf_CTFs/pico/quackme# ./main
You have now entered the Duck Web, and you're in for a honkin' good time.
Can you figure out my trick?
test
That's all folks.
```

**Expected:** root@kali:/media/sf_CTFs/pico/quackme# r2 main
 -- Beer in mind.
[0x080484e0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x080484e0]> afl
0x08048400    3 35           sym._init
0x08048440    1 6            sym.imp.getline
0x08048450    1 6            sym.imp.__stack_chk_fail
0x08048460    1 6            sym.imp.malloc
0x08048470    1 6            sym.imp.puts
0x08048480    1 6            sym.imp.exit
0x08048490    1 6            sym.imp.strlen
0x080484a0    1 6            sym.imp.__libc_start_main
0x080484b0    1 6            sym.imp.setvbuf
0x080484c0    1 6            sym.imp.memset
0x080484d0    1 6            fcn.080484d0
0x080484e0    1 33           entry0
0x08048510    1 4            sym.__x86.get_pc_thunk.bx
0x08048520    4 43           sym.deregister_tm_clones
0x08048550    4 53           sym.register_tm_clones
0x08048590    3 30           sym.__do_global_dtors_aux
0x080485b0    4 43   -> 40   entry1.init
0x080485db    6 103          sym.read_input
0x08048642
...
[0x08048715]> s sym.do_magic
[0x08048642]> VV
...
[0x08048858]> pcp  0x19 @ obj.sekrutBuffer
import struct
buf = struct.pack ("25B", *[
0x29,0x06,0x16,0x4f,0x2b,0x35,0x30,0x1e,0x51,0x1b,0x5b,
0x1

### exploitation: Solution: (command 2)

Let's run the supplied binary: Not to much to work with. The next step is launching a disassembler: The magic seems to happen in sym.do_magic, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just read the input, calculate it's length and allocate a new buffer. Assuming the allocation was successful, we jump to the [gd] block: Renaming: Here we memset the buffer and initialize some helper variables. What

Documented artifact:
.----------------------------------------.
| [0x8048642]                            |
| (fcn) sym.do_magic 211                 |
|   sym.do_magic ();                     |
| ; var int local_1dh @ ebp-0x1d         |
| ; var int local_1ch @ ebp-0x1c         |
| ; var int local_18h @ ebp-0x18         |
| ; var int local_14h @ ebp-0x14         |
| ; var int local_10h @ ebp-0x10         |
| ; var int local_ch @ ebp-0xc           |
| ; CALL XREF from sym.main (0x804874a)  |
| push ebp                               |
| mov ebp, esp                           |
| ; '('                                  |
| sub esp, 0x28                          |
| call sym.read_input;[ga]               |
| mov dword [local_14h], eax             |
| sub esp, 0xc                           |
| push dword [local_14h]                 |
| ; size_t strlen(const char *s)         |
| call sym.imp.strlen;[gb]               |
| add esp, 0x10                          |
| mov dword [local_10h], eax

**Expected:** root@kali:/media/sf_CTFs/pico/quackme# r2 main
 -- Beer in mind.
[0x080484e0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x080484e0]> afl
0x08048400    3 35           sym._init
0x08048440    1 6            sym.imp.getline
0x08048450    1 6            sym.imp.__stack_chk_fail
0x08048460    1 6            sym.imp.malloc
0x08048470    1 6            sym.imp.puts
0x08048480    1 6            sym.imp.exit
0x08048490    1 6            sym.imp.strlen
0x080484a0    1 6            sym.imp.__libc_start_main
0x080484b0    1 6            sym.imp.setvbuf
0x080484c0    1 6            sym.imp.memset
0x080484d0    1 6            fcn.080484d0
0x080484e0    1 33           entry0
0x08048510    1 4            sym.__x86.get_pc_thunk.bx
0x08048520    4 43           sym.deregister_tm_clones
0x08048550    4 53           sym.register_tm_clones
0x08048590    3 30           sym.__do_global_dtors_aux
0x080485b0    4 43   -> 40   entry1.init
0x080485db    6 103          sym.read_input
0x08048642
...
[0x08048715]> s sym.do_magic
[0x08048642]> VV
...
[0x08048858]> pcp  0x19 @ obj.sekrutBuffer
import struct
buf = struct.pack ("25B", *[
0x29,0x06,0x16,0x4f,0x2b,0x35,0x30,0x1e,0x51,0x1b,0x5b,
0x1

### exploitation: Solution: (command 3)

Let's run the supplied binary: Not to much to work with. The next step is launching a disassembler: The magic seems to happen in sym.do_magic, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just read the input, calculate it's length and allocate a new buffer. Assuming the allocation was successful, we jump to the [gd] block: Renaming: Here we memset the buffer and initialize some helper variables. What

Documented artifact:
Press  to return to Visual mode.
:> afvn input local_14h
:> afvn input_len local_10h
:> afvn new_buffer local_ch

**Expected:** root@kali:/media/sf_CTFs/pico/quackme# r2 main
 -- Beer in mind.
[0x080484e0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x080484e0]> afl
0x08048400    3 35           sym._init
0x08048440    1 6            sym.imp.getline
0x08048450    1 6            sym.imp.__stack_chk_fail
0x08048460    1 6            sym.imp.malloc
0x08048470    1 6            sym.imp.puts
0x08048480    1 6            sym.imp.exit
0x08048490    1 6            sym.imp.strlen
0x080484a0    1 6            sym.imp.__libc_start_main
0x080484b0    1 6            sym.imp.setvbuf
0x080484c0    1 6            sym.imp.memset
0x080484d0    1 6            fcn.080484d0
0x080484e0    1 33           entry0
0x08048510    1 4            sym.__x86.get_pc_thunk.bx
0x08048520    4 43           sym.deregister_tm_clones
0x08048550    4 53           sym.register_tm_clones
0x08048590    3 30           sym.__do_global_dtors_aux
0x080485b0    4 43   -> 40   entry1.init
0x080485db    6 103          sym.read_input
0x08048642
...
[0x08048715]> s sym.do_magic
[0x08048642]> VV
...
[0x08048858]> pcp  0x19 @ obj.sekrutBuffer
import struct
buf = struct.pack ("25B", *[
0x29,0x06,0x16,0x4f,0x2b,0x35,0x30,0x1e,0x51,0x1b,0x5b,
0x1

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/quackme.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/quackme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
