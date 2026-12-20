# be-quick-or-be-dead-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4294562308A2C83`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/be-quick-or-be-dead-1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/be-quick-or-be-dead-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

You find this when searching for some music, which leads you to be-quick-or-be-dead-1. Can you run it fast enough? Attached was a binary file.

## Concept

You find this when searching for some music, which leads you to be-quick-or-be-dead-1. Can you run it fast enough? Attached was a binary file.

## Objective

Reproduce the documented solution for be-quick-or-be-dead-1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

file, radare2

## Phases

### exploitation: Solution:

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: Let's take a look at the main function: It sets a timer, gets the key and prints the flag. What is this timer? After 1 second (mov dword [local_ch], 1 ), the alarm handler will be triggered and terminate the program. So, the first thing that jumps to mind, even before analyzing the rest of the program, is to just nop-out the set_timer call. We move to "write mode" with

```bash
root@kali:/media/sf_CTFs/pico/be-quick-or-be-dead-1/v2# ./be-quick-or-be-dead-1 Be Quick Or Be Dead 1
=====================

Calculating key...
You need a faster machine. Bye bye.
```

**Expected:** [0x004005a0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x004005a0]> afl
0x004004e8    3 26           sym._init
0x00400520    1 6            sym.imp.putchar
0x00400530    1 6            sym.imp.puts
0x00400540    1 6            sym.imp.printf
0x00400550    1 6            sym.imp.alarm
0x00400560    1 6            sym.imp.__libc_start_main
0x00400570    1 6            sym.imp.__sysv_signal
0x00400580    1 6            sym.imp.exit
0x00400590    1 6            fcn.00400590
0x004005a0    1 41           entry0
0x004005d0    4 50   -> 41   sym.deregister_tm_clones
0x00400610    4 58   -> 55   sym.register_tm_clones
0x00400650    3 28           sym.__do_global_dtors_aux
0x00400670    4 38   -> 35   entry1.init
0x00400696    6 112          sym.decrypt_flag
0x00400706    3 29           sym.calculate_key
0x00400723    1 31           sym.alarm_handler
0x00400742    3 84           sym.set_timer
0x00400796    1 43           sym.get_key
0x004007c1    1 40           sym.print_flag
...
[0x004005a0]> VV @ sym.main
.---------------------------------------------------.
|  0x400827                                         |
| ;-- main:                                         |
| (fc

### exploitation: Solution: (command 2)

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: Let's take a look at the main function: It sets a timer, gets the key and prints the flag. What is this timer? After 1 second (mov dword [local_ch], 1 ), the alarm handler will be triggered and terminate the program. So, the first thing that jumps to mind, even before analyzing the rest of the program, is to just nop-out the set_timer call. We move to "write mode" with

```bash
r2 be-quick-or-be-dead-1
```

**Expected:** [0x004005a0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x004005a0]> afl
0x004004e8    3 26           sym._init
0x00400520    1 6            sym.imp.putchar
0x00400530    1 6            sym.imp.puts
0x00400540    1 6            sym.imp.printf
0x00400550    1 6            sym.imp.alarm
0x00400560    1 6            sym.imp.__libc_start_main
0x00400570    1 6            sym.imp.__sysv_signal
0x00400580    1 6            sym.imp.exit
0x00400590    1 6            fcn.00400590
0x004005a0    1 41           entry0
0x004005d0    4 50   -> 41   sym.deregister_tm_clones
0x00400610    4 58   -> 55   sym.register_tm_clones
0x00400650    3 28           sym.__do_global_dtors_aux
0x00400670    4 38   -> 35   entry1.init
0x00400696    6 112          sym.decrypt_flag
0x00400706    3 29           sym.calculate_key
0x00400723    1 31           sym.alarm_handler
0x00400742    3 84           sym.set_timer
0x00400796    1 43           sym.get_key
0x004007c1    1 40           sym.print_flag
...
[0x004005a0]> VV @ sym.main
.---------------------------------------------------.
|  0x400827                                         |
| ;-- main:                                         |
| (fc

### exploitation: Solution: (command 3)

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: Let's take a look at the main function: It sets a timer, gets the key and prints the flag. What is this timer? After 1 second (mov dword [local_ch], 1 ), the alarm handler will be triggered and terminate the program. So, the first thing that jumps to mind, even before analyzing the rest of the program, is to just nop-out the set_timer call. We move to "write mode" with

```bash
root@kali:/media/sf_CTFs/pico/be-quick-or-be-dead-1/v2# ./be-quick-or-be-dead-1
Be Quick Or Be Dead 1
=====================

Calculating key...
Done calculating key
Printing flag:
<REDACTED_FLAG>
```

**Expected:** [0x004005a0]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x004005a0]> afl
0x004004e8    3 26           sym._init
0x00400520    1 6            sym.imp.putchar
0x00400530    1 6            sym.imp.puts
0x00400540    1 6            sym.imp.printf
0x00400550    1 6            sym.imp.alarm
0x00400560    1 6            sym.imp.__libc_start_main
0x00400570    1 6            sym.imp.__sysv_signal
0x00400580    1 6            sym.imp.exit
0x00400590    1 6            fcn.00400590
0x004005a0    1 41           entry0
0x004005d0    4 50   -> 41   sym.deregister_tm_clones
0x00400610    4 58   -> 55   sym.register_tm_clones
0x00400650    3 28           sym.__do_global_dtors_aux
0x00400670    4 38   -> 35   entry1.init
0x00400696    6 112          sym.decrypt_flag
0x00400706    3 29           sym.calculate_key
0x00400723    1 31           sym.alarm_handler
0x00400742    3 84           sym.set_timer
0x00400796    1 43           sym.get_key
0x004007c1    1 40           sym.print_flag
...
[0x004005a0]> VV @ sym.main
.---------------------------------------------------.
|  0x400827                                         |
| ;-- main:                                         |
| (fc

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/be-quick-or-be-dead-1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/be-quick-or-be-dead-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
