# learn gdb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2C200BE7E272207`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/learn gdb.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/learn%20gdb.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Using a debugging tool will be extremely useful on your missions. Can you run this program in gdb and find the flag? Attached was a binary file.

## Concept

Using a debugging tool will be extremely useful on your missions. Can you run this program in gdb and find the flag? Attached was a binary file.

## Objective

Reproduce the documented solution for learn gdb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

python, pwntools, gdb, file, radare2

## Phases

### exploitation: Solution:

Let's run the file: Simple enough. Let's inspect it with a disassembler: The program simply decrypts the flag, stores the result in the global variable called flag_buf (according to the print, verified by disassembly too) and exits. Using GDB, we can easily break right after the decryption and inspect the flag. It's pretty straightforward to perform this directly with GDB, but it seemed like a good chance to practice using the pwntools GDB class: Output: The script launches GDB which in turn lau

```bash
root@kali:/media/sf_CTFs/pico/learn_gdb# ./run
Decrypting the Flag into global variable 'flag_buf'
.....................................
Finished Reading Flag into global variable 'flag_buf'. Exiting.
```

**Expected:** root@kali:/media/sf_CTFs/pico/learn_gdb# r2 run
 -- In visual mode press 'c' to toggle the cursor mode. Use tab to navigate
[0x00400690]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x00400690]> afl
0x004005c0    3 26           sym._init
0x004005f0    1 6            sym.imp.putchar
0x00400600    1 6            sym.imp.puts
0x00400610    1 6            sym.imp.__stack_chk_fail
0x00400620    1 6            sym.imp.__libc_start_main
0x00400630    1 6            sym.imp.strtol
0x00400640    1 6            sym.imp.malloc
0x00400650    1 6            sym.imp.setvbuf
0x00400660    1 6            sym.imp.exit
0x00400670    1 6            sym.imp.usleep
0x00400680    1 6            fcn.00400680
0x00400690    1 41           entry0
0x004006c0    4 50   -> 41   sym.deregister_tm_clones
0x00400700    4 58   -> 55   sym.register_tm_clones
0x00400740    3 28           sym.__do_global_dtors_aux
0x00400760    4 38   -> 35   entry1.init
0x00400786   11 323          sym.decrypt_flag
0x00
...
root@kali:/media/sf_CTFs/pico/learn_gdb# python solve.py 
[+] Starting local process '/usr/bin/gdbserver': pid 1356
[*] running in new terminal: /usr/bin/gdb -q  "./run" -x "/tmp/pwnPv3xeB.gdb"
[

### exploitation: Solution: (command 2)

Let's run the file: Simple enough. Let's inspect it with a disassembler: The program simply decrypts the flag, stores the result in the global variable called flag_buf (according to the print, verified by disassembly too) and exits. Using GDB, we can easily break right after the decryption and inspect the flag. It's pretty straightforward to perform this directly with GDB, but it seemed like a good chance to practice using the pwntools GDB class: Output: The script launches GDB which in turn lau

```python
from pwn import *

gdb_script = """
b decrypt_flag
c
fin
printf "Flag: %s", flag_buf
call printf("%s", flag_buf)
q
"""

p = gdb.debug("./run", gdb_script)
print p.recvall()
p.wait()
```

**Expected:** root@kali:/media/sf_CTFs/pico/learn_gdb# r2 run
 -- In visual mode press 'c' to toggle the cursor mode. Use tab to navigate
[0x00400690]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x00400690]> afl
0x004005c0    3 26           sym._init
0x004005f0    1 6            sym.imp.putchar
0x00400600    1 6            sym.imp.puts
0x00400610    1 6            sym.imp.__stack_chk_fail
0x00400620    1 6            sym.imp.__libc_start_main
0x00400630    1 6            sym.imp.strtol
0x00400640    1 6            sym.imp.malloc
0x00400650    1 6            sym.imp.setvbuf
0x00400660    1 6            sym.imp.exit
0x00400670    1 6            sym.imp.usleep
0x00400680    1 6            fcn.00400680
0x00400690    1 41           entry0
0x004006c0    4 50   -> 41   sym.deregister_tm_clones
0x00400700    4 58   -> 55   sym.register_tm_clones
0x00400740    3 28           sym.__do_global_dtors_aux
0x00400760    4 38   -> 35   entry1.init
0x00400786   11 323          sym.decrypt_flag
0x00
...
root@kali:/media/sf_CTFs/pico/learn_gdb# python solve.py 
[+] Starting local process '/usr/bin/gdbserver': pid 1356
[*] running in new terminal: /usr/bin/gdb -q  "./run" -x "/tmp/pwnPv3xeB.gdb"
[

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/learn gdb.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/learn%20gdb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
