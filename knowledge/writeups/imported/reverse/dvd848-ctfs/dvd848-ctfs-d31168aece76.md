# be-quick-or-be-dead-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39F41C88F1F61758`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/be-quick-or-be-dead-2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/be-quick-or-be-dead-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

As you enjoy this music even more, another executable be-quick-or-be-dead-2 shows up. Can you run this fast enough too? Attached was a binary file.

## Concept

As you enjoy this music even more, another executable be-quick-or-be-dead-2 shows up. Can you run this fast enough too? Attached was a binary file.

## Objective

Reproduce the documented solution for be-quick-or-be-dead-2 and recover the flag.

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

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: The main function is similar to be-quick-or-be-dead-1. However, this time, if we disable the timer, we hang and the program does not return in a reasonable time. Like last time, the get_key function calls the calculate_key function, which holds the important logic: This function calls fib with 1067 as a parameter. Believe it or not, fib calculates the nth member of the

```bash
root@kali:/media/sf_CTFs/pico/be-quick-or-be-dead-2/v2# ./be-quick-or-be-dead-2
Be Quick Or Be Dead 2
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
0x00400706    4 69           sym.fib
0x0040074b    1 16           sym.calculate_key
0x0040075b    1 31           sym.alarm_handler
0x0040077a    3 84           sym.set_timer
0x004007ce    1 43           sym.get_key
0x0040
...
[0x004007ce]> s sym.calculate_key
[0x0040074b]> pdf
/ (fcn) sym.calculate_key 16
|   sym.calculate_key ();
|           ; CALL XREF from sym.get_key (0x4007e1)
|           0x0040074b      55

### exploitation: Solution: (command 2)

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: The main function is similar to be-quick-or-be-dead-1. However, this time, if we disable the timer, we hang and the program does not return in a reasonable time. Like last time, the get_key function calls the calculate_key function, which holds the important logic: This function calls fib with 1067 as a parameter. Believe it or not, fib calculates the nth member of the

```bash
r2 be-quick-or-be-dead-2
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
0x00400706    4 69           sym.fib
0x0040074b    1 16           sym.calculate_key
0x0040075b    1 31           sym.alarm_handler
0x0040077a    3 84           sym.set_timer
0x004007ce    1 43           sym.get_key
0x0040
...
[0x004007ce]> s sym.calculate_key
[0x0040074b]> pdf
/ (fcn) sym.calculate_key 16
|   sym.calculate_key ();
|           ; CALL XREF from sym.get_key (0x4007e1)
|           0x0040074b      55

### exploitation: Solution: (command 3)

Let's run the file: Time to analyze the program. We'll use Radare2. Analyze the binary with aa and list the functions with afl: The main function is similar to be-quick-or-be-dead-1. However, this time, if we disable the timer, we hang and the program does not return in a reasonable time. Like last time, the get_key function calls the calculate_key function, which holds the important logic: This function calls fib with 1067 as a parameter. Believe it or not, fib calculates the nth member of the

Documented artifact:
.-------------------------------------------------.
              | [0x400706]                                      |
              | (fcn) sym.fib 69                                |
              |   sym.fib (int arg1);                           |
              | ; var int local_24h @ rbp-0x24                  |
              | ; var int local_14h @ rbp-0x14                  |
              | ; arg int arg1 @ rdi                            |
              | ; CALL XREFS from sym.fib (0x400728, 0x400737)  |
              | ; CALL XREF from sym.calculate_key (0x400754)   |
              | push rbp                                        |
              | mov rbp, rsp                                    |
              | push rbx                                        |
              | ; '('                                           |
              | sub rsp, 0x28                                   |
              | ; arg1                                          |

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
0x00400706    4 69           sym.fib
0x0040074b    1 16           sym.calculate_key
0x0040075b    1 31           sym.alarm_handler
0x0040077a    3 84           sym.set_timer
0x004007ce    1 43           sym.get_key
0x0040
...
[0x004007ce]> s sym.calculate_key
[0x0040074b]> pdf
/ (fcn) sym.calculate_key 16
|   sym.calculate_key ();
|           ; CALL XREF from sym.get_key (0x4007e1)
|           0x0040074b      55

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/be-quick-or-be-dead-2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/be-quick-or-be-dead-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
