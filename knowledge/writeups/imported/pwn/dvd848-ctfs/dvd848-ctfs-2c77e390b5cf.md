# Here's a LIBC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F3A0AEC0B93430C`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Heres_a_LIBC.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Heres_a_LIBC.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** picoCTF
**Difficulty:** 

## Description

I am once again asking for you to pwn this binary A binary file, a makefile and a LIBC were attached.

## Concept

I am once again asking for you to pwn this binary A binary file, a makefile and a LIBC were attached.

## Objective

Reproduce the documented solution for Here's a LIBC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

Let's run the attached file: Looks like an echo server that changes the case of the input. Let's check the decompiled output: The program prints the greeting (after converting its case) and then enters an infinite loop of do_stuff: The program uses scanf to read an unlimited amount of characters from the user into a buffer of length 112, then converts the case of the first 100 characters. This allows us to conveniently overflow the user_input buffer and perform a ROP attack. Using our ROP chain,

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Heres_a_LIBC]
└─$ ./vuln
WeLcOmE To mY EcHo sErVeR!
test
TeSt
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Heres_a_LIBC]
└─$ python3 exploit.py
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/vuln'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
    RUNPATH:  b'./'
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/provided_libc.so.6'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to mercury.picoctf.net on port 24159: Done
[+] Starting local process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln': pid 6054
[*] Process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' stopped with exit code -11 (SIGSEGV) (pid 6054)
[+] Parsing corefile...: Done
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/core.6054'
    Arch:      amd64-64-little
    RIP:       0x400770
    RSP:       0x7ffd5d757638
    Exe:       '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' (0x400000)
    Fault:     0x6161616161616172
[*] Overflow offs

### exploitation: Solution (command 2)

Let's run the attached file: Looks like an echo server that changes the case of the input. Let's check the decompiled output: The program prints the greeting (after converting its case) and then enters an infinite loop of do_stuff: The program uses scanf to read an unlimited amount of characters from the user into a buffer of length 112, then converts the case of the first 100 characters. This allows us to conveniently overflow the user_input buffer and perform a ROP attack. Using our ROP chain,

```c
void main(undefined4 param_1,undefined8 param_2)

{
  uint converted_char;
  char acStack168 [24];
  undefined8 uStack144;
  undefined8 local_88;
  undefined4 local_7c;
  undefined8 local_78;
  undefined8 local_70;
  undefined8 local_68;
  undefined2 local_60;
  undefined local_5e;
  char *output;
  undefined8 local_48;
  ulong limit;
  __gid_t local_34;
  ulong i;
  
  uStack144 = 0x40079c;
  local_88 = param_2;
  local_7c = param_1;
  setbuf(stdout,(char *)0x0);
  uStack144 = 0x4007a1;
  local_34 = getegid();
  uStack144 = 0x4007bb;
  setresgid(local_34,local_34,local_34);
  limit = 27;
  local_78 = 0x20656d6f636c6557;
  local_70 = 0x636520796d206f74;
  local_68 = 0x6576726573206f68;
  local_60 = 0x2172;
  local_5e = 0;
  local_48 = 0x1a;
  output = acStack168;
  i = 0;
  while (i < limit) {
    converted_char = convert_case(*(byte *)((long)&local_78 + i),i);
    output[i] = (char)converted_char;
    i = i + 1;
  }
  puts(output);
  do {
    do_stuff();
  } while( true );
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Heres_a_LIBC]
└─$ python3 exploit.py
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/vuln'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
    RUNPATH:  b'./'
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/provided_libc.so.6'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to mercury.picoctf.net on port 24159: Done
[+] Starting local process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln': pid 6054
[*] Process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' stopped with exit code -11 (SIGSEGV) (pid 6054)
[+] Parsing corefile...: Done
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/core.6054'
    Arch:      amd64-64-little
    RIP:       0x400770
    RSP:       0x7ffd5d757638
    Exe:       '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' (0x400000)
    Fault:     0x6161616161616172
[*] Overflow offs

### exploitation: Solution (command 3)

Let's run the attached file: Looks like an echo server that changes the case of the input. Let's check the decompiled output: The program prints the greeting (after converting its case) and then enters an infinite loop of do_stuff: The program uses scanf to read an unlimited amount of characters from the user into a buffer of length 112, then converts the case of the first 100 characters. This allows us to conveniently overflow the user_input buffer and perform a ROP attack. Using our ROP chain,

```c
void do_stuff(void)

{
  uint converted_char;
  undefined line_feed;
  byte user_input [112];
  undefined8 local_18;
  ulong i;
  
  local_18 = 0;
  __isoc99_scanf("%[^\n]",user_input);
  __isoc99_scanf(&DAT_0040093a,&line_feed);
  i = 0;
  while (i < 100) {
    converted_char = convert_case(user_input[i],i);
    user_input[i] = (byte)converted_char;
    i = i + 1;
  }
  puts((char *)user_input);
  return;
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Heres_a_LIBC]
└─$ python3 exploit.py
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/vuln'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
    RUNPATH:  b'./'
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/provided_libc.so.6'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
[+] Opening connection to mercury.picoctf.net on port 24159: Done
[+] Starting local process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln': pid 6054
[*] Process '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' stopped with exit code -11 (SIGSEGV) (pid 6054)
[+] Parsing corefile...: Done
[*] '/media/sf_CTFs/pico/Heres_a_LIBC/core.6054'
    Arch:      amd64-64-little
    RIP:       0x400770
    RSP:       0x7ffd5d757638
    Exe:       '/media/sf_CTFs/pico/Heres_a_LIBC/vuln' (0x400000)
    Fault:     0x6161616161616172
[*] Overflow offs

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Heres_a_LIBC.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Heres_a_LIBC.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
