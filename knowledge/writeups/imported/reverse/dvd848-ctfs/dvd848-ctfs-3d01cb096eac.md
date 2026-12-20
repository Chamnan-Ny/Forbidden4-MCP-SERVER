# quackme up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-766DA9C0E10087C2`
> Repository: Dvd848/CTFs
> Original path: 2018_picoCTF/quackme up.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/quackme%20up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

The duck puns continue. Can you crack, I mean quack this program as well? A binary was attached.

## Concept

The duck puns continue. Can you crack, I mean quack this program as well? A binary was attached.

## Objective

Reproduce the documented solution for quackme up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, radare2

## Phases

### exploitation: Solution:

Let's run the supplied binary: Looks like we will have to crack some ciphertext, but not to much to work with for now. The next step is launching a disassembler: The magic seems to happen in sym.encrypt, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just calculate the input length and initialize some local variable. We then jump to the [gd] block, which starts a loop: The loop is executed for i in 0..i

```bash
root@kali:/media/sf_CTFs/pico/quackme_up# ./main
We're moving along swimmingly. Is this one too fowl for you?
Enter text to encrypt: test
Here's your ciphertext: 51 40 21 51
Now quack it! : 11 80 20 E0 22 53 72 A1 01 41 55 20 A0 C0 25 E3 35 40 55 30 85 55 70 20 C1
That's all folks.
```

**Expected:** root@kali:/media/sf_CTFs/pico/quackme_up# r2 main
 -- Your endian swaps
[0x08048450]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048450]> afl
0x08048398    3 35           sym._init
0x080483d0    1 6            sym.imp.getline
0x080483e0    1 6            sym.imp.printf
0x080483f0    1 6            sym.imp.__stack_chk_fail
0x08048400    1 6            sym.imp.puts
0x08048410    1 6            sym.imp.strlen
0x08048420    1 6            sym.imp.__libc_start_main
0x08048430    1 6            sym.imp.putchar
0x08048440    1 6            fcn.08048440
0x08048450    1 33           entry0
0x08048480    1 4            sym.__x86.get_pc_thunk.bx
0x08048490    4 43           sym.deregister_tm_clones
0x080484c0    4 53           sym.register_tm_clones
0x08048500    3 30           sym.__do_global_dtors_aux
0x08048520    4 43   -> 40   entry1.init
0x0804854b    6 117          sym.read_input
0x080485c0    1 17           sym.do_magic
0x080485d1    1 39           sym.rol4
0x080485f
...
[0x080486f6]> s sym.encrypt
[0x0804867f]> VV
...
[*] Decrypting 118020E0225372A101415520A0C025E33540553085557020C1
<REDACTED_FLAG>

### exploitation: Solution: (command 2)

Let's run the supplied binary: Looks like we will have to crack some ciphertext, but not to much to work with for now. The next step is launching a disassembler: The magic seems to happen in sym.encrypt, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just calculate the input length and initialize some local variable. We then jump to the [gd] block, which starts a loop: The loop is executed for i in 0..i

Documented artifact:
.----------------------------------------.
| [0x804867f]                            |
| (fcn) sym.encrypt 119                  |
|   sym.encrypt (int arg_8h);            |
| ; var int local_11h @ ebp-0x11         |
| ; var int local_10h @ ebp-0x10         |
| ; var int local_ch @ ebp-0xc           |
| ; arg int arg_8h @ ebp+0x8             |
| ; CALL XREF from sym.main (0x8048735)  |
| push ebp                               |
| mov ebp, esp                           |
| sub esp, 0x18                          |
| sub esp, 0xc                           |
| push dword [arg_8h]                    |
| ; size_t strlen(const char *s)         |
| call sym.imp.strlen;[ga]               |
| add esp, 0x10                          |
| mov dword [local_ch], eax              |
| mov dword [local_10h], 0               |
| jmp 0x80486e9;[gb]                     |
`----------------------------------------'

**Expected:** root@kali:/media/sf_CTFs/pico/quackme_up# r2 main
 -- Your endian swaps
[0x08048450]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048450]> afl
0x08048398    3 35           sym._init
0x080483d0    1 6            sym.imp.getline
0x080483e0    1 6            sym.imp.printf
0x080483f0    1 6            sym.imp.__stack_chk_fail
0x08048400    1 6            sym.imp.puts
0x08048410    1 6            sym.imp.strlen
0x08048420    1 6            sym.imp.__libc_start_main
0x08048430    1 6            sym.imp.putchar
0x08048440    1 6            fcn.08048440
0x08048450    1 33           entry0
0x08048480    1 4            sym.__x86.get_pc_thunk.bx
0x08048490    4 43           sym.deregister_tm_clones
0x080484c0    4 53           sym.register_tm_clones
0x08048500    3 30           sym.__do_global_dtors_aux
0x08048520    4 43   -> 40   entry1.init
0x0804854b    6 117          sym.read_input
0x080485c0    1 17           sym.do_magic
0x080485d1    1 39           sym.rol4
0x080485f
...
[0x080486f6]> s sym.encrypt
[0x0804867f]> VV
...
[*] Decrypting 118020E0225372A101415520A0C025E33540553085557020C1
<REDACTED_FLAG>

### exploitation: Solution: (command 3)

Let's run the supplied binary: Looks like we will have to crack some ciphertext, but not to much to work with for now. The next step is launching a disassembler: The magic seems to happen in sym.encrypt, let's inspect it: The first block of logic: We'll rename local variables as we go by entering command mode with ':', e.g.: In this block, we just calculate the input length and initialize some local variable. We then jump to the [gd] block, which starts a loop: The loop is executed for i in 0..i

Documented artifact:
Press  to return to Visual mode.
:> afvn input arg_8h
:> afvn input_len local_ch
:> afvn i local_10h

**Expected:** root@kali:/media/sf_CTFs/pico/quackme_up# r2 main
 -- Your endian swaps
[0x08048450]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x08048450]> afl
0x08048398    3 35           sym._init
0x080483d0    1 6            sym.imp.getline
0x080483e0    1 6            sym.imp.printf
0x080483f0    1 6            sym.imp.__stack_chk_fail
0x08048400    1 6            sym.imp.puts
0x08048410    1 6            sym.imp.strlen
0x08048420    1 6            sym.imp.__libc_start_main
0x08048430    1 6            sym.imp.putchar
0x08048440    1 6            fcn.08048440
0x08048450    1 33           entry0
0x08048480    1 4            sym.__x86.get_pc_thunk.bx
0x08048490    4 43           sym.deregister_tm_clones
0x080484c0    4 53           sym.register_tm_clones
0x08048500    3 30           sym.__do_global_dtors_aux
0x08048520    4 43   -> 40   entry1.init
0x0804854b    6 117          sym.read_input
0x080485c0    1 17           sym.do_magic
0x080485d1    1 39           sym.rol4
0x080485f
...
[0x080486f6]> s sym.encrypt
[0x0804867f]> VV
...
[*] Decrypting 118020E0225372A101415520A0C025E33540553085557020C1
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_picoCTF/quackme up.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_picoCTF/quackme%20up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
