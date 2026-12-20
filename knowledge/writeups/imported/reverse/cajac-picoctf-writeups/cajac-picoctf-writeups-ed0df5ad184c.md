# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B645419FE3FA27FF`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Reverse.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Reverse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/372 There are several ways to solve this challenge. Here are three solutions presented in increasing difficulty.

## Concept

Challenge link: https://learn.cylabacademy.org/library/372 There are several ways to solve this challenge. Here are three solutions presented in increasing difficulty.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Searching for strings solution
- Decompiling with Ghidra solution
- Debugging in GDB solution

## Tools

gdb, strings, file, ghidra

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/372 There are several ways to solve this challenge. Here are three solutions presented in increasing difficulty.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Try reversing this file? Can ya?

I forgot the password to this file. Please find it for me?

Hints:
(None)

### exploitation: Searching for strings solution

On easy challenges it's always recommended to search for the flag in plain text with strings. And indeed, the flag is visable among the strings.

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Reverse]
└─$ strings -a -n 8 ret 
/lib64/ld-linux-x86-64.so.2
libc.so.6
__isoc99_scanf

[]A\A]A^A_
Enter the password to unlock this file: 
You entered: %s
Password correct, please see flag: <REDACTED_FLAG>

}

### exploitation: Decompiling with Ghidra solution

A more sofisticated solution is to decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on the main function to show the decompiled version of it. And there the flag is again.

```c
undefined8 main(void)

{
 int iVar1;
 long in_FS_OFFSET;
 char local_68 [48];
 undefined8 local_38;
 undefined8 local_30;
 undefined8 local_28;
 undefined8 local_20;
 undefined8 local_18;
 long local_10;
 
 local_10 = *(long *)(in_FS_OFFSET + 0x28);
 local_38 = 0x7b4654436f636970;
 local_30 = 0x337633725f666c33;
 local_28 = 0x75735f676e693572;
 local_20 = 0x6c75663535656363;
 local_18 = 0x346434316237645f;
 printf("Enter the password to unlock this file: ");
 __isoc99_scanf(&DAT_00102031,local_68);
 printf("You entered: %s\n",local_68);
 iVar1 = strcmp(local_68,(char *)&local_38);
 if (iVar1 == 0) {
 puts("Password correct, please see flag: <REDACTED_FLAG>

}"); <----- Here
 puts((char *)&local_38);
 }
 else {
 puts("Access denied");
 }
 if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
 /* WARNING: Subroutine does not return */
 __stack_chk_fail();
 }
 return 0;
}
```

**Expected:** show the decompiled version of it.

### exploitation: Debugging in GDB solution

A more advanced solution is to debug the file in GDB and examine the strings that are compared. Start GDB in quite mode and then set the disassembly format to intel, which I prefer. Disassemble the main function and look for the place where the string comparison is done Note that the comparision in done at main+176 and that the registers RSI and RDI is setup just before the call to strcmp. Set a breakpoint there and run the program. When prompted enter your password guess, 'test' in this case. E

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Reverse]
└─$ gdb -q ret
Reading symbols from ret...
(No debugging symbols found in ret)
(gdb) set disassembly-flavor intel
```

**Expected:** (gdb) disass main
Dump of assembler code for function main:
 0x00000000000011c9 : endbr64 
 0x00000000000011cd : push rbp
 0x00000000000011ce : mov rbp,rsp
 0x00000000000011d1 : sub rsp,0x60
 0x00000000000011d5 : mov rax,QWORD PTR fs:0x28
 0x00000000000011de : mov QWORD PTR [rbp-0x8],rax
 0x00000000000011e2 : xor eax,eax
 0x00000000000011e4 : movabs rax,0x7b4654436f636970
 0x00000000000011ee : movabs rdx,0x337633725f666c33
 0x00000000000011f8 : mov QWORD PTR [rbp-0x30],rax
 0x00000000000011fc : mov QWORD PTR [rbp-0x28],rdx
 0x0000000000001200 : movabs rax,0x75735f676e693572
 0x000000000000120a : movabs rdx,0x6c75663535656363
 0x0000000000001214 : mov QWORD PTR [rbp-0x20],rax
 0x0000000000001218 : mov QWORD PTR [rbp-0x18],rdx
 0x000000000000121c : movabs rax,0x346434316237645f
 0x0000000000001226 : mov QWORD PTR [rbp-0x10],rax
 0x000000000000122a : lea rdi,[rip+0xdd7] # 0x2008
 0x0000000000001231 <+104
...
(gdb) break *main+176
Breakpoint 1 at 0x1279
(gdb) r
Starting program: /CTFs/picoCTF/picoCTF_2023/Reverse_Engineering/Reverse/ret 
[Thread debugging using libthread_db enabled]
Using host libthre

### exploitation: Debugging in GDB solution (command 2)

A more advanced solution is to debug the file in GDB and examine the strings that are compared. Start GDB in quite mode and then set the disassembly format to intel, which I prefer. Disassemble the main function and look for the place where the string comparison is done Note that the comparision in done at main+176 and that the registers RSI and RDI is setup just before the call to strcmp. Set a breakpoint there and run the program. When prompted enter your password guess, 'test' in this case. E

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2023/Reverse_Engineering/Reverse]
└─$ ./ret
Enter the password to unlock this file: <REDACTED_FLAG>

You entered: <REDACTED_FLAG>

Password correct, please see flag: <REDACTED_FLAG>

} ``` For additional information, please see the references below. ### References - [gdb - Linux manual page](https://man7.org/linux/man-pages/man1/gdb.1.html) - [Ghidra - Homepage](https://ghidra-sre.org/) - [Intel Assembly Syntax - Wikipedia](https://en.wikipedia.org/wiki/X86_assembly_language#Syntax) - [String (computer science) - Wikipedia](https://en.wikipedia.org/wiki/String_(computer_science)) - [strings - Linux manual page](https://man7.org/linux/man-pages/man1/strings.1.html)
```

**Expected:** (gdb) disass main
Dump of assembler code for function main:
 0x00000000000011c9 : endbr64 
 0x00000000000011cd : push rbp
 0x00000000000011ce : mov rbp,rsp
 0x00000000000011d1 : sub rsp,0x60
 0x00000000000011d5 : mov rax,QWORD PTR fs:0x28
 0x00000000000011de : mov QWORD PTR [rbp-0x8],rax
 0x00000000000011e2 : xor eax,eax
 0x00000000000011e4 : movabs rax,0x7b4654436f636970
 0x00000000000011ee : movabs rdx,0x337633725f666c33
 0x00000000000011f8 : mov QWORD PTR [rbp-0x30],rax
 0x00000000000011fc : mov QWORD PTR [rbp-0x28],rdx
 0x0000000000001200 : movabs rax,0x75735f676e693572
 0x000000000000120a : movabs rdx,0x6c75663535656363
 0x0000000000001214 : mov QWORD PTR [rbp-0x20],rax
 0x0000000000001218 : mov QWORD PTR [rbp-0x18],rdx
 0x000000000000121c : movabs rax,0x346434316237645f
 0x0000000000001226 : mov QWORD PTR [rbp-0x10],rax
 0x000000000000122a : lea rdi,[rip+0xdd7] # 0x2008
 0x0000000000001231 <+104
...
(gdb) break *main+176
Breakpoint 1 at 0x1279
(gdb) r
Starting program: /CTFs/picoCTF/picoCTF_2023/Reverse_Engineering/Reverse/ret 
[Thread debugging using libthread_db enabled]
Using host libthre

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Reverse.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Reverse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
