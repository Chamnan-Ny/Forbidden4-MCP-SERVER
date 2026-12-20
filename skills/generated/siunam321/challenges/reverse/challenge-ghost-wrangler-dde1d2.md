---
id: challenge-ghost-wrangler-dde1d2
name: Ghost Wrangler
description: Who you gonna call? Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's a ELF 64-bit LSB pie executable!
category: reverse
triggers: [ghost wrangler, decompilation, unknown, ghost, wrangler]
tools: [gdb, strings, file, ltrace]
artifacts: [.zip, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-cb0635fd199e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ghost Wrangler

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-cb0635fd199e.json` (`TECH-6E54B66EDD48D411`)
**Source validation:** `imported`

## When to use

- Ghost Wrangler
- decompilation
- Unknown

## Steps

### 1. Background

Who you gonna call? Difficulty: Easy Overall difficulty for me: Very easy In this challenge, we can download a file: It's a ELF 64-bit LSB pie executable! Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler] └─# unzip rev_ghost_wrangler.zip Archive: rev_ghost_wrangler.zip creating: rev_ghost_wrangler/ inflating: rev_ghost_wrangler/ghost ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler] └─# file rev_ghost_wrangler/ghost rev_ghost_wrangler/ghost: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=810d0f9271ec04d80a2eee6ff2afd9367da3c3dd, for GNU/Linux 3.2.0, not stripped ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Ghost-Wrangler] └─# chmod +x rev_ghost_wrangler/ghost

### 2. Find the flag

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f Documented artifact: ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# ./ghost | _| I've managed to trap the flag ghost in this box, but it's turned invisible! Can you figure out how to reveal them?

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# strings ghost [...] [24m| I've managed to trap the flag ghost in this box, but it's turned invisible! Can you figure out how to reveal them? [...] ... ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# gdb ./ghost [...] gef➤ ... gef➤ break *get_flag Breakpoint 1 at 0x1155 gef➤ run Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost [Thread debuggin

### 3. Find the flag (command 2)

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f Documented artifact: ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# ltrace ./ghost malloc(41) = 0x55a62f1aa2a0 memset(0x55a62f1aa2a0, '\0', 41) = 0x55a62f1aa2a0 printf("%s\r|\033[4m%*.c\033[24m| I've managed "..., "<REDACTED_FLAG>"..., 40, '_'<REDACTED_FLAG>'ve managed to trap the flag ghost in this box, but it's turned invisible! Can you figure out how to reveal them? ) = 208 +++ exited (status 0) +++

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# strings ghost [...] [24m| I've managed to trap the flag ghost in this box, but it's turned invisible! Can you figure out how to reveal them? [...] ... ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# gdb ./ghost [...] gef➤ ... gef➤ break *get_flag Breakpoint 1 at 0x1155 gef➤ run Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost [Thread debuggin

### 4. Find the flag (command 3)

It's a good practice don't blindly run any executable you downloaded from online, I'll use strings to see anything weird: Looks good. Try to run it? Hmm... It seems like the flag get loaded into memory, but it didn't print the flag out... How about using ltrace to trace all system calls from the executable? Like cat, ls commands. Ohh! Hmm... But we only see half of the flag. Let's use gdb to find the full flag! Then, I'll use info functions to list all the functions in this executable: The get_f Documented artifact: gef➤ info functions All defined functions: Non-debugging symbols: 0x0000000000001000 _init 0x0000000000001030 printf@plt 0x0000000000001040 memset@plt 0x0000000000001050 malloc@plt 0x0000000000001060 __cxa_finalize@plt 0x0000000000001070 _start 0x00000000000010a0 deregister_tm_clones 0x00000000000010d0 register_tm_clones 0x0000000000001110 __do_global_dtors_aux 0x0000000000001150 frame_dummy 0x0000000000001155 get_flag 0x00000000000011c2 main 0x0000000000001210 __libc_csu_i

**Expected:** ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# strings ghost [...] [24m| I've managed to trap the flag ghost in this box, but it's turned invisible! Can you figure out how to reveal them? [...] ... ┌──(root🌸siunam)-[~/…/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler] └─# gdb ./ghost [...] gef➤ ... gef➤ break *get_flag Breakpoint 1 at 0x1155 gef➤ run Starting program: /root/ctf/HackTheBoo/Reversing/Ghost-Wrangler/rev_ghost_wrangler/ghost [Thread debuggin

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
