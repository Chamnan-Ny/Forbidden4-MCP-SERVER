# Ghost Wrangler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E54B66EDD48D411`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Reversing/Ghost-Wrangler/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Reversing/Ghost-Wrangler/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Who you gonna call? Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's a ELF 64-bit LSB pie executable!

## Concept

Who you gonna call? Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's a ELF 64-bit LSB pie executable!

## Objective

Reproduce the documented solution for Ghost Wrangler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

gdb, strings, file, ltrace

## Phases

### analysis: Background

Who you gonna call? Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's a ELF 64-bit LSB pie executable!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler]
└─# unzip rev_ghost_wrangler.zip 
Archive:  rev_ghost_wrangler.zip
   creating: rev_ghost_wrangler/
  inflating: rev_ghost_wrangler/ghost  
                                                                                                         
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler]
└─# file rev_ghost_wrangler/ghost 
rev_ghost_wrangler/ghost: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=810d0f9271ec04d80a2eee6ff2afd9367da3c3dd, for GNU/Linux 3.2.0, not stripped
                                                                                                         
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler]
└─# chmod +x rev_ghost_wrangler/ghost

### flag_recovery: Find the flag

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f

Documented artifact:
┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# ./ghost 
|                                       _| I've managed to trap the flag ghost in this box, but it's turned invisible!
Can you figure out how to reveal them?

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# strings ghost                
[...]
[24m| I've managed to trap the flag ghost in this box, but it's turned invisible!
Can you figure out how to reveal them?
[...]
...
┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# gdb ./ghost
[...]
gef➤
...
gef➤  break *get_flag
Breakpoint 1 at 0x1155
gef➤  run
Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost 
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/x86_64-linux-gnu/libthread_db.so.1".

Breakpoint 1, 0x0000555555555155 in get_flag ()
[...]
...
gef➤  next
Single stepping until exit from function get_flag,
which has no line number information.
0x00005555555551d4 in main ()

[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────── registers ────
$rax   : 0x005555555592a0  →  "<REDACTED_FLAG>"
$rbx   : 0x0               
$rcx   : 0x7d              
$rdx   : 0x7d              
$rsp   : 0x007fffffffdc60  →  0x0000000000000000
$rbp   : 0x00

### flag_recovery: Find the flag (command 2)

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f

Documented artifact:
┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# ltrace ./ghost         
malloc(41)                                                      = 0x55a62f1aa2a0
memset(0x55a62f1aa2a0, '\0', 41)                                = 0x55a62f1aa2a0
printf("%s\r|\033[4m%*.c\033[24m| I've managed "..., "<REDACTED_FLAG>"..., 40, '_'<REDACTED_FLAG>'ve managed to trap the flag ghost in this box, but it's turned invisible!
Can you figure out how to reveal them?
) = 208
+++ exited (status 0) +++

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# strings ghost                
[...]
[24m| I've managed to trap the flag ghost in this box, but it's turned invisible!
Can you figure out how to reveal them?
[...]
...
┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# gdb ./ghost
[...]
gef➤
...
gef➤  break *get_flag
Breakpoint 1 at 0x1155
gef➤  run
Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost 
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/x86_64-linux-gnu/libthread_db.so.1".

Breakpoint 1, 0x0000555555555155 in get_flag ()
[...]
...
gef➤  next
Single stepping until exit from function get_flag,
which has no line number information.
0x00005555555551d4 in main ()

[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────── registers ────
$rax   : 0x005555555592a0  →  "<REDACTED_FLAG>"
$rbx   : 0x0               
$rcx   : 0x7d              
$rdx   : 0x7d              
$rsp   : 0x007fffffffdc60  →  0x0000000000000000
$rbp   : 0x00

### flag_recovery: Find the flag (command 3)

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f

Documented artifact:
gef➤  info functions
All defined functions:

Non-debugging symbols:
0x0000000000001000  _init
0x0000000000001030  printf@plt
0x0000000000001040  memset@plt
0x0000000000001050  malloc@plt
0x0000000000001060  __cxa_finalize@plt
0x0000000000001070  _start
0x00000000000010a0  deregister_tm_clones
0x00000000000010d0  register_tm_clones
0x0000000000001110  __do_global_dtors_aux
0x0000000000001150  frame_dummy
0x0000000000001155  get_flag
0x00000000000011c2  main
0x0000000000001210  __libc_csu_init
0x0000000000001270  __libc_csu_fini
0x0000000000001274  _fini

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# strings ghost                
[...]
[24m| I've managed to trap the flag ghost in this box, but it's turned invisible!
Can you figure out how to reveal them?
[...]
...
┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler]
└─# gdb ./ghost
[...]
gef➤
...
gef➤  break *get_flag
Breakpoint 1 at 0x1155
gef➤  run
Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost 
[Thread debugging using libthread_db enabled]
Using host libthread_db library "/lib/x86_64-linux-gnu/libthread_db.so.1".

Breakpoint 1, 0x0000555555555155 in get_flag ()
[...]
...
gef➤  next
Single stepping until exit from function get_flag,
which has no line number information.
0x00005555555551d4 in main ()

[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────── registers ────
$rax   : 0x005555555592a0  →  "<REDACTED_FLAG>"
$rbx   : 0x0               
$rcx   : 0x7d              
$rdx   : 0x7d              
$rsp   : 0x007fffffffdc60  →  0x0000000000000000
$rbp   : 0x00

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Reversing/Ghost-Wrangler/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Reversing/Ghost-Wrangler/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
