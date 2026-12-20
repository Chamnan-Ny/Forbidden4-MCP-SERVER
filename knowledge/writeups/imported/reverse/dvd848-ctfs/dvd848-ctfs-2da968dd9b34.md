# keygen-me-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D53D6C67BD110F1A`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/keygen-me-1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/keygen-me-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you generate a valid product key for the validation program? A binary file was attached.

## Concept

Can you generate a valid product key for the validation program? A binary file was attached.

## Objective

Reproduce the documented solution for keygen-me-1 and recover the flag.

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

Let's run the executable: As expected, we need to provide a product key. Time to disassemble. The overview of main is as follows: Let's start with check_valid_key: It iterates through all the characters in the key, check that they comply with check_valid_char, and makes sure that the key length is 0x10. check_valid_char simply checks that the character is a digit or an uppercase letter. The real logic is in validate_key: Translated to Python, this is equivalent to: The ord function has a custom

```bash
root@kali:/media/sf_CTFs/pico/keygen-me-1# ./activate
Usage: ./activate
```

**Expected:** root@kali:/media/sf_CTFs/pico/keygen-me-1# r2 activate
 -- There's no way you could crash radare2. No. Way.
[0x08048500]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048500]> afl
0x08048410    3 35           sym._init
0x08048450    1 6            sym.imp.printf
0x08048460    1 6            sym.imp.fgets
0x08048470    1 6            sym.imp.fclose
0x08048480    1 6            sym.imp.__stack_chk_fail
0x08048490    1 6            sym.imp.puts
0x080484a0    1 6            sym.imp.exit
0x080484b0    1 6            sym.imp.strlen
0x080484c0    1 6            sym.imp.__libc_start_main
0x080484d0    1 6            sym.imp.setvbuf
0x080484e0    1 6            sym.imp.fopen
0x080484f0    1 6            fcn.080484f0
0x08048500    1 33           entry0
0x08048530    1 4            sym.__x86.get_pc_thunk.bx
0x08048540    4 43           sym.deregister_tm_clones
0x08048570    4 53           sym.register_tm_clones
0x080485b0    3 30           sym.__do_global_dtors_aux
0x080485d0 
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python solve.py
[*] Validating key: ZZZZZZZZZZZZZZZZ
[*] ecx: 0x0
[*] ord(key[-1]): 0x23
False
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python sol

### exploitation: Solution: (command 2)

Let's run the executable: As expected, we need to provide a product key. Time to disassemble. The overview of main is as follows: Let's start with check_valid_key: It iterates through all the characters in the key, check that they comply with check_valid_char, and makes sure that the key length is 0x10. check_valid_char simply checks that the character is a digit or an uppercase letter. The real logic is in validate_key: Translated to Python, this is equivalent to: The ord function has a custom

Documented artifact:
.---------------------------------.
                                     | [0x804881d]                     |
                                     | 0x0804883a call sym.imp.setvbuf |
                                     `---------------------------------'
                                             f t
                                             | |
                                             | '----------------------.
    .----------------------------------------'                        |
    |                                                                 |
.-----------------------------------------------.                 .-------------------------------------.
|  0x8048847 [gf]                               |                 |  0x804885e [gb]                     |
| 0x0804884a str.Usage:_._activate__PRODUCT_KEY |                 | 0x0804886a call sym.check_valid_key |
| 0x0804884f call sym.imp.puts                  |                 `------------------------

**Expected:** root@kali:/media/sf_CTFs/pico/keygen-me-1# r2 activate
 -- There's no way you could crash radare2. No. Way.
[0x08048500]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048500]> afl
0x08048410    3 35           sym._init
0x08048450    1 6            sym.imp.printf
0x08048460    1 6            sym.imp.fgets
0x08048470    1 6            sym.imp.fclose
0x08048480    1 6            sym.imp.__stack_chk_fail
0x08048490    1 6            sym.imp.puts
0x080484a0    1 6            sym.imp.exit
0x080484b0    1 6            sym.imp.strlen
0x080484c0    1 6            sym.imp.__libc_start_main
0x080484d0    1 6            sym.imp.setvbuf
0x080484e0    1 6            sym.imp.fopen
0x080484f0    1 6            fcn.080484f0
0x08048500    1 33           entry0
0x08048530    1 4            sym.__x86.get_pc_thunk.bx
0x08048540    4 43           sym.deregister_tm_clones
0x08048570    4 53           sym.register_tm_clones
0x080485b0    3 30           sym.__do_global_dtors_aux
0x080485d0 
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python solve.py
[*] Validating key: ZZZZZZZZZZZZZZZZ
[*] ecx: 0x0
[*] ord(key[-1]): 0x23
False
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python sol

### exploitation: Solution: (command 3)

Let's run the executable: As expected, we need to provide a product key. Time to disassemble. The overview of main is as follows: Let's start with check_valid_key: It iterates through all the characters in the key, check that they comply with check_valid_char, and makes sure that the key length is 0x10. check_valid_char simply checks that the character is a digit or an uppercase letter. The real logic is in validate_key: Translated to Python, this is equivalent to: The ord function has a custom

Documented artifact:
.--------------------------------------.
                                          | [0x804870a]                          |
                                          | (fcn) sym.check_valid_key 103        |
                                          |   sym.check_valid_key (int key);     |
                                          | ; var int c @ ebp-0x5                |
                                          | ; var int i @ ebp-0x4                |
                                          | ; arg int key @ ebp+0x8              |
                                          | ; CALL XREF from main (0x804886a)    |
                                          | push ebp                             |
                                          | mov ebp, esp                         |
                                          | sub esp, 0x10                        |
                                          | ; [0x8:4]=-1                         |

**Expected:** root@kali:/media/sf_CTFs/pico/keygen-me-1# r2 activate
 -- There's no way you could crash radare2. No. Way.
[0x08048500]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048500]> afl
0x08048410    3 35           sym._init
0x08048450    1 6            sym.imp.printf
0x08048460    1 6            sym.imp.fgets
0x08048470    1 6            sym.imp.fclose
0x08048480    1 6            sym.imp.__stack_chk_fail
0x08048490    1 6            sym.imp.puts
0x080484a0    1 6            sym.imp.exit
0x080484b0    1 6            sym.imp.strlen
0x080484c0    1 6            sym.imp.__libc_start_main
0x080484d0    1 6            sym.imp.setvbuf
0x080484e0    1 6            sym.imp.fopen
0x080484f0    1 6            fcn.080484f0
0x08048500    1 33           entry0
0x08048530    1 4            sym.__x86.get_pc_thunk.bx
0x08048540    4 43           sym.deregister_tm_clones
0x08048570    4 53           sym.register_tm_clones
0x080485b0    3 30           sym.__do_global_dtors_aux
0x080485d0 
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python solve.py
[*] Validating key: ZZZZZZZZZZZZZZZZ
[*] ecx: 0x0
[*] ord(key[-1]): 0x23
False
...
root@kali:/media/sf_CTFs/pico/keygen-me-1# python sol

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/keygen-me-1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/keygen-me-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
