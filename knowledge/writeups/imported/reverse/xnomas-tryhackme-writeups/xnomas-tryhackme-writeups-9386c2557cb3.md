# Classic Passwd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78150C9A68BDA1E7`
> Repository: xnomas/TryHackMe-Writeups
> Original path: Classic Passwd/README.md
> Source: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/Classic%20Passwd/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

After downloading the binary, I ran a few checks: Probably time for some r2.

## Concept

After downloading the binary, I ran a few checks: Probably time for some r2.

## Objective

Reproduce the documented solution for Classic Passwd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Starting off
- Starting off (command 2)
- Starting off (command 3)
- r2

## Tools

strings, file, binwalk, radare2, ltrace

## Phases

### analysis: Starting off

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# file Challenge.Challenge
Challenge.Challenge: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b80ce38cb25d043128bc2c4e1e122c3d4fbba7f7, for GNU/Linux 3.2.0, not stripped
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge 
/lib64/ld-linux-x86-64.so.2
strcpy
exit
__isoc99_scanf
puts
printf
__cxa_finalize
strcmp
__libc_start_main
libc.so.6
GLIBC_2.7
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
u/UH
Made by H
4non
https://H
github.cH
om/n0obiH
AGB6js5dH
9dkGf
[]A\A]A^A_
Insert your username: 
Welcome
Authentication Error
<REDACTED_FLAG> <-- FANCY THAT!
;*3$"
GCC: (Debian 10.2.0-16) 10.2.0
crtstuff.c
deregister_tm_clones
__do_global_dtors_aux
completed.0
__do_global_dtors_aux_fini_array_entry
frame_dummy
__frame_dummy_init_array_entry
Challenge.c
__FRAME_END__
__init_array_end
_DYNAMIC
__init_array_start
__GNU_EH_FRAME_HDR
_GLOBAL_OFFSET_TABLE_
__libc_csu_fini
_ITM_deregisterTMCloneTable
strcpy@@GLIBC_2.2.5
puts@@GLIBC_2.2.5
vuln
_edata
printf@@GLIBC_2.2.5
__libc_start_main@@GLIBC_2.2.5
__data_start
strcmp@@GLIBC_2.2.5
__gmon_start__
__dso_handle
_IO_stdin_used
__libc_csu_init
__bss_start
main
__isoc99_scan

### analysis: Starting off (command 2)

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# binwalk Challenge.Challenge

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             ELF, 64-bit LSB shared object, AMD x86-64, version 1 (SYSV)
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge 
/lib64/ld-linux-x86-64.so.2
strcpy
exit
__isoc99_scanf
puts
printf
__cxa_finalize
strcmp
__libc_start_main
libc.so.6
GLIBC_2.7
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
u/UH
Made by H
4non
https://H
github.cH
om/n0obiH
AGB6js5dH
9dkGf
[]A\A]A^A_
Insert your username: 
Welcome
Authentication Error
<REDACTED_FLAG> <-- FANCY THAT!
;*3$"
GCC: (Debian 10.2.0-16) 10.2.0
crtstuff.c
deregister_tm_clones
__do_global_dtors_aux
completed.0
__do_global_dtors_aux_fini_array_entry
frame_dummy
__frame_dummy_init_array_entry
Challenge.c
__FRAME_END__
__init_array_end
_DYNAMIC
__init_array_start
__GNU_EH_FRAME_HDR
_GLOBAL_OFFSET_TABLE_
__libc_csu_fini
_ITM_deregisterTMCloneTable
strcpy@@GLIBC_2.2.5
puts@@GLIBC_2.2.5
vuln
_edata
printf@@GLIBC_2.2.5
__libc_start_main@@GLIBC_2.2.5
__data_start
strcmp@@GLIBC_2.2.5
__gmon_start__
__dso_handle
_IO_stdin_used
__libc_csu_init
__bss_start
main
__isoc99_scan

### analysis: Starting off (command 3)

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# ./Challenge.Challenge
Insert your username:
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge 
/lib64/ld-linux-x86-64.so.2
strcpy
exit
__isoc99_scanf
puts
printf
__cxa_finalize
strcmp
__libc_start_main
libc.so.6
GLIBC_2.7
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
u/UH
Made by H
4non
https://H
github.cH
om/n0obiH
AGB6js5dH
9dkGf
[]A\A]A^A_
Insert your username: 
Welcome
Authentication Error
<REDACTED_FLAG> <-- FANCY THAT!
;*3$"
GCC: (Debian 10.2.0-16) 10.2.0
crtstuff.c
deregister_tm_clones
__do_global_dtors_aux
completed.0
__do_global_dtors_aux_fini_array_entry
frame_dummy
__frame_dummy_init_array_entry
Challenge.c
__FRAME_END__
__init_array_end
_DYNAMIC
__init_array_start
__GNU_EH_FRAME_HDR
_GLOBAL_OFFSET_TABLE_
__libc_csu_fini
_ITM_deregisterTMCloneTable
strcpy@@GLIBC_2.2.5
puts@@GLIBC_2.2.5
vuln
_edata
printf@@GLIBC_2.2.5
__libc_start_main@@GLIBC_2.2.5
__data_start
strcmp@@GLIBC_2.2.5
__gmon_start__
__dso_handle
_IO_stdin_used
__libc_csu_init
__bss_start
main
__isoc99_scan

### analysis: r2

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           ; var int64_t var_2c0h @ rbp-0x2c0
│           ; var int64_t var_23eh @ rbp-0x23e
│           ; var int64_t var_236h @ rbp-0x236
│           ; var int64_t var_232h @ rbp-0x232
│           ; var int64_t var_230h @ rbp-0x230
│           ; var int64_t var_30h @ rbp-0x30
│           ; var int64_t var_28h @ rbp-0x28
│           ; var int64_t var_20h @ rbp-0x20
│           ; var int64_t var_18h @ rbp-0x18
│           ; var int64_t var_16h @ rbp-0x16
│           ; var int64_t var_dh @ rbp-0xd
│           ; var int64_t var_5h @ rbp-0x5
│           ; var int64_t var_1h @ rbp-0x1
```

**Expected:** [0x7f7b77356090]> pdf @main
            ; DATA XREF from entry0 @ 0x564a4392e0bd
┌ 31: int main (int argc, char **argv, char **envp);
│           0x564a4392e2f6      55             push rbp
│           0x564a4392e2f7      4889e5         mov rbp, rsp
│           0x564a4392e2fa      b800000000     mov eax, 0
│           0x564a4392e2ff      e881feffff     call sym.vuln
│           0x564a4392e304      b800000000     mov eax, 0
│           0x564a4392e309      e87bffffff     call sym.gfl
│           0x564a4392e30e      b800000000     mov eax, 0
│           0x564a4392e313      5d             pop rbp
└           0x564a4392e314      c3             ret
[0x7f7b77356090]>
...
[0x7f7b77356090]> pdf @sym.gfl
            ; CALL XREF from main @ 0x564a4392e309
┌ 109: sym.gfl ();
│           ; var int64_t var_8h @ rbp-0x8
│           ; var int64_t var_4h @ rbp-0x4
│           0x564a4392e289      55             push rbp
│           0x564a4392e28a      4889e5         mov rbp, rsp
│           0x564a4392e28d      4883ec10       sub rsp, 0x10
│           0x564a4392e291      c745fcd5c852.  mov dword [var_4h], 0x52c8d5
│       ┌─ 0x564a439

### analysis: r2 (command 2)

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           0x564a4392e185      55             push rbp
│           0x564a4392e186      4889e5         mov rbp, rsp
│           0x564a4392e189      4881ecc00200.  sub rsp, 0x2c0
│           0x564a4392e190      48b84d616465.  movabs rax, 0x207962206564614d ; 'Made by '
│           0x564a4392e19a      488945f3       mov qword [var_dh], rax
│           0x564a4392e19e      c745fb346e6f.  mov dword [var_5h], 0x6e6f6e34 ; '4non'
│           0x564a4392e1a5      c645ff00       mov byte [var_1h], 0
│           0x564a4392e1a9      48b868747470.  movabs rax, 0x2f2f3a7370747468 ; 'https://'
│           0x564a4392e1b3      48ba67697468.  movabs rdx, 0x632e627568746967 ; 'github.c'
│           0x564a4392e1bd      488945d0       mov qword [var_30h], rax
│           0x564a4392e1c1      488955d8       mov qword [var_28h], rdx
│           0x564a4392e1c5      48b86f6d2f6e.  movabs rax, 0x69626f306e2f6d6f ; 'om/n0obi'
│           0x564a4392e1cf      488945e0       mov qword [var_20h], rax
│           0x564a4392e1d3      66c745e87434   mov word [var_18h], 0x3474 ; 't4'
```

**Expected:** [0x7f7b77356090]> pdf @main
            ; DATA XREF from entry0 @ 0x564a4392e0bd
┌ 31: int main (int argc, char **argv, char **envp);
│           0x564a4392e2f6      55             push rbp
│           0x564a4392e2f7      4889e5         mov rbp, rsp
│           0x564a4392e2fa      b800000000     mov eax, 0
│           0x564a4392e2ff      e881feffff     call sym.vuln
│           0x564a4392e304      b800000000     mov eax, 0
│           0x564a4392e309      e87bffffff     call sym.gfl
│           0x564a4392e30e      b800000000     mov eax, 0
│           0x564a4392e313      5d             pop rbp
└           0x564a4392e314      c3             ret
[0x7f7b77356090]>
...
[0x7f7b77356090]> pdf @sym.gfl
            ; CALL XREF from main @ 0x564a4392e309
┌ 109: sym.gfl ();
│           ; var int64_t var_8h @ rbp-0x8
│           ; var int64_t var_4h @ rbp-0x4
│           0x564a4392e289      55             push rbp
│           0x564a4392e28a      4889e5         mov rbp, rsp
│           0x564a4392e28d      4883ec10       sub rsp, 0x10
│           0x564a4392e291      c745fcd5c852.  mov dword [var_4h], 0x52c8d5
│       ┌─ 0x564a439

### analysis: r2 (command 3)

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           0x564a4392e1dd      48b841474236.  movabs rax, 0x6435736a36424741 ; 'AGB6js5d'
│           0x564a4392e1e7      488985c2fdff.  mov qword [var_23eh], rax
│           0x564a4392e1ee      c785cafdffff.  mov dword [var_236h], 0x476b6439 ; '9dkG'
│           0x564a4392e1f8      66c785cefdff.  mov word [var_232h], 0x37 ; '7' ; 55
│           0x564a4392e201      488d3dfc0d00.  lea rdi, str.Insert_your_username:_ ; 0x564a4392f004 ; "Insert your username: "
│           0x564a4392e208      b800000000     mov eax, 0
│           0x564a4392e20d      e83efeffff     call sym.imp.printf     ; int printf(const char *format)
```

**Expected:** [0x7f7b77356090]> pdf @main
            ; DATA XREF from entry0 @ 0x564a4392e0bd
┌ 31: int main (int argc, char **argv, char **envp);
│           0x564a4392e2f6      55             push rbp
│           0x564a4392e2f7      4889e5         mov rbp, rsp
│           0x564a4392e2fa      b800000000     mov eax, 0
│           0x564a4392e2ff      e881feffff     call sym.vuln
│           0x564a4392e304      b800000000     mov eax, 0
│           0x564a4392e309      e87bffffff     call sym.gfl
│           0x564a4392e30e      b800000000     mov eax, 0
│           0x564a4392e313      5d             pop rbp
└           0x564a4392e314      c3             ret
[0x7f7b77356090]>
...
[0x7f7b77356090]> pdf @sym.gfl
            ; CALL XREF from main @ 0x564a4392e309
┌ 109: sym.gfl ();
│           ; var int64_t var_8h @ rbp-0x8
│           ; var int64_t var_4h @ rbp-0x4
│           0x564a4392e289      55             push rbp
│           0x564a4392e28a      4889e5         mov rbp, rsp
│           0x564a4392e28d      4883ec10       sub rsp, 0x10
│           0x564a4392e291      c745fcd5c852.  mov dword [var_4h], 0x52c8d5
│       ┌─ 0x564a439

### analysis: Different method

The other way to solve this would be to run ltrace:

Documented artifact:
root@kali:~/CTFs/TryHackMe/classicpassword# ltrace ./Challenge.Challenge 
printf("Insert your username: ")                                                    = 22
__isoc99_scanf(0x558b2944d01b, 0x7ffc0749c890, 0, 0Insert your username: aweawie
)                                = 1
strcpy(0x7ffc0749c800, "aweawie")                                                   = 0x7ffc0749c800
strcmp("aweawie", "**********")                                                  = 32
puts("\nAuthentication Error"
Authentication Error
)                                                      = 22
exit(0 
+++ exited (status 0) +++

## Source

- Repository: `xnomas/TryHackMe-Writeups`
- Path: `Classic Passwd/README.md`
- Commit: `32b0e52657a746cd5ceeb229f0b1c4faa27e68b1`
- URL: https://github.com/xnomas/TryHackMe-Writeups/blob/32b0e52657a746cd5ceeb229f0b1c4faa27e68b1/Classic%20Passwd/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
