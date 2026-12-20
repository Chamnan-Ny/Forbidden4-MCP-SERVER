# Pwn2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10C3BFCB5B723725`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Pwn2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Pwn2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

A binary file was attached, in addition to an address and port.

## Concept

A binary file was attached, in addition to an address and port.

## Objective

Reproduce the documented solution for Pwn2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, checksec, file, ghidra, radare2

## Phases

### exploitation: Solution:

Let's run the binary: It's not very clear what this does, let's check the disassembly: The program receives user input via gets, so we can overflow it. Where would we like to jump to? print_flag from the function list seems like a good choice. However, we have a problem - ASLR (PIE) is enabled and we can't easily hardcode print_flag's address as the return address: Let's see what else we can find - select_func seems like the next place to look. Here's the decompiled source of the function (using

```c
void select_func(char *func_name)
{
  int res;
  char lcl_func_name [30];
  undefined *func_ptr;
  
  strncpy(lcl_func_name,func_name,0x1f);
  res = strcmp(lcl_func_name,"one");
  func_ptr = two;
  if (res == 0) {
    func_ptr = one;
  }
  (*(code *)func_ptr)();
  return;
}
```

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn2# ./pwn2
Which function would you like to call?
test
...
root@kali:/media/sf_CTFs/tamu/Pwn2# r2 pwn2
 -- Follow the white rabbit
[0x00000570]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x00000570]> afl
0x00000000   53 1093 -> 1100 sym.imp.__cxa_finalize
0x0000049c    3 35           sym._init
0x000004d0    1 6            sym.imp.strcmp
0x000004e0    1 6            sym.imp.gets
0x000004f0    1 6            sym.imp._IO_getc
0x00000500    1 6            sym.imp.puts
0x00000510    1 6            sym.imp.__libc_start_main
0x00000520    1 6            sym.imp.setvbuf
0x00000530    1 6            sym.imp.fopen
0x00000540    1 6            sym.imp.putchar
0x00000550    1 6            sym.imp.strncpy
0x00000560    1 6            fcn.00000560
0x00000568    1 6            fcn.00000568
0x00000570    1 49           entry0
0x000005a2    1 4            fcn.000005a2
0x000005b0    1 4            sym.__x86.get_pc_thunk.bx
0x000005c0    4 58   -> 53   sym.deregister_tm_clones
0x00000600    4 71           sym.register_tm_clones
0x00000650    5
...
root@kali:/media/sf_CTFs/tamu/Pwn2# checksec.sh -f ./pwn2
RELRO           STACK CANARY      NX

### exploitation: Solution: (command 2)

Let's run the binary: It's not very clear what this does, let's check the disassembly: The program receives user input via gets, so we can overflow it. Where would we like to jump to? print_flag from the function list seems like a good choice. However, we have a problem - ASLR (PIE) is enabled and we can't easily hardcode print_flag's address as the return address: Let's see what else we can find - select_func seems like the next place to look. Here's the decompiled source of the function (using

Documented artifact:
/ (fcn) sym.select_func 93
|   sym.select_func (char *func_name);
|           ; var char *lcl_func_name @ ebp-0x2a
|           ; var int func_ptr @ ebp-0xc
|           ; var int local_4h @ ebp-0x4
|           ; arg char *func_name @ ebp+0x8
|           ; CALL XREF from sym.main (0x838)
|           0x0000077f      55             push ebp
|           0x00000780      89e5           mov ebp, esp
|           0x00000782      53             push ebx
|           0x00000783      83ec34         sub esp, 0x34
|           0x00000786      e825feffff     call sym.__x86.get_pc_thunk.bx
|           0x0000078b      81c32d180000   add ebx, 0x182d
|           0x00000791      8d83f5e6ffff   lea eax, [ebx - 0x190b]
|           0x00000797      8945f4         mov dword [func_ptr], eax
|           0x0000079a      83ec04         sub esp, 4
|           0x0000079d      6a1f           push 0x1f                   ; size_t  n
|           0x0000079f      ff7508         push dword [func_name]

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn2# ./pwn2
Which function would you like to call?
test
...
root@kali:/media/sf_CTFs/tamu/Pwn2# r2 pwn2
 -- Follow the white rabbit
[0x00000570]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x00000570]> afl
0x00000000   53 1093 -> 1100 sym.imp.__cxa_finalize
0x0000049c    3 35           sym._init
0x000004d0    1 6            sym.imp.strcmp
0x000004e0    1 6            sym.imp.gets
0x000004f0    1 6            sym.imp._IO_getc
0x00000500    1 6            sym.imp.puts
0x00000510    1 6            sym.imp.__libc_start_main
0x00000520    1 6            sym.imp.setvbuf
0x00000530    1 6            sym.imp.fopen
0x00000540    1 6            sym.imp.putchar
0x00000550    1 6            sym.imp.strncpy
0x00000560    1 6            fcn.00000560
0x00000568    1 6            fcn.00000568
0x00000570    1 49           entry0
0x000005a2    1 4            fcn.000005a2
0x000005b0    1 4            sym.__x86.get_pc_thunk.bx
0x000005c0    4 58   -> 53   sym.deregister_tm_clones
0x00000600    4 71           sym.register_tm_clones
0x00000650    5
...
root@kali:/media/sf_CTFs/tamu/Pwn2# checksec.sh -f ./pwn2
RELRO           STACK CANARY      NX

### exploitation: Solution: (command 3)

Let's run the binary: It's not very clear what this does, let's check the disassembly: The program receives user input via gets, so we can overflow it. Where would we like to jump to? print_flag from the function list seems like a good choice. However, we have a problem - ASLR (PIE) is enabled and we can't easily hardcode print_flag's address as the return address: Let's see what else we can find - select_func seems like the next place to look. Here's the decompiled source of the function (using

```c
strncpy(lcl_func_name,func_name,0x1f);
  res = strcmp(lcl_func_name,"one");
  func_ptr = two;
```

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn2# ./pwn2
Which function would you like to call?
test
...
root@kali:/media/sf_CTFs/tamu/Pwn2# r2 pwn2
 -- Follow the white rabbit
[0x00000570]> aa
[x] Analyze all flags starting with sym. and entry0 (aa)
[0x00000570]> afl
0x00000000   53 1093 -> 1100 sym.imp.__cxa_finalize
0x0000049c    3 35           sym._init
0x000004d0    1 6            sym.imp.strcmp
0x000004e0    1 6            sym.imp.gets
0x000004f0    1 6            sym.imp._IO_getc
0x00000500    1 6            sym.imp.puts
0x00000510    1 6            sym.imp.__libc_start_main
0x00000520    1 6            sym.imp.setvbuf
0x00000530    1 6            sym.imp.fopen
0x00000540    1 6            sym.imp.putchar
0x00000550    1 6            sym.imp.strncpy
0x00000560    1 6            fcn.00000560
0x00000568    1 6            fcn.00000568
0x00000570    1 49           entry0
0x000005a2    1 4            fcn.000005a2
0x000005b0    1 4            sym.__x86.get_pc_thunk.bx
0x000005c0    4 58   -> 53   sym.deregister_tm_clones
0x00000600    4 71           sym.register_tm_clones
0x00000650    5
...
root@kali:/media/sf_CTFs/tamu/Pwn2# checksec.sh -f ./pwn2
RELRO           STACK CANARY      NX

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Pwn2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Pwn2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
