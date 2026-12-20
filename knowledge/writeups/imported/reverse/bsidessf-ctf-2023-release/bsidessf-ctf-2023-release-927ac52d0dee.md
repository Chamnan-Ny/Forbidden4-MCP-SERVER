# Flight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C6D62FCAC9CD311`
> Repository: BSidesSF/ctf-2023-release
> Original path: flight/writeup/Flight.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flight/writeup/Flight.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

Flight is a binary exploitation challenge which acts as a navigation computer for a spaceship. The final prompt is vulnerable to a buffer overflow. Since the binary has DEP enabled, ROP must be used to make a call to system and get a reverse shell. Since ASLR isn't enabled, the address for the destination variable, which is controlled by the user, can be determined before runtime and will act as the parameter to system.

## Concept

Flight is a binary exploitation challenge which acts as a navigation computer for a spaceship. The final prompt is vulnerable to a buffer overflow. Since the binary has DEP enabled, ROP must be used to make a call to system and get a reverse shell. Since ASLR isn't enabled, the address for the destination variable, which is controlled by the user, can be determined before runtime and will act as the parameter to system.

## Objective

Reproduce the documented solution for Flight and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, gdb, objdump, strings, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/flight/distfiles]
└─━ [*]$ ./flight
Welcome to the ISS Destructor navigation computer
Please enter the password
>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/flight/distfiles]
└─━ [*]$ strings flight
/lib/ld-linux.so.2
_IO_stdin_used
__libc_start_main

...

Welcome to the ISS Destructor navigation computer
Please enter the password
%40s
73f46e5e-7c23-11ed-a1eb-0242ac120002
Are you ready to take off? (Y/N)
Where would you like to go?

...

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/flight/distfiles]
└─━ [*]$ ./flight
Welcome to the ISS Destructor navigation computer
Please enter the password
> 73f46e5e-7c23-11ed-a1eb-0242ac120002
Password accepted
Are you ready to take off? (Y/N)
>

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/flight/distfiles]
└─━ [*]$ ./flight
Welcome to the ISS Destructor navigation computer
Please enter the password
> 73f46e5e-7c23-11ed-a1eb-0242ac120002
Password accepted
Are you ready to take off? (Y/N)
> Y
Where would you like to go?
> asdf
Beginning journey to asdf
You have arrived at asdf
Would you like to land or continue flying? (land/continue)
> continue
Where would you like to go?
> test
Beginning journey to test
You have arrived at test
Would you like to land or continue flying? (land/continue)
> land
Landing at test
The local time is: Tue Dec 20 05:18:15 PM CST 2022
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/flight/distfiles]
└─━ [*]$

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
1 void main(void)
2 
3 {
4   run();
5   return;
6 }
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
1 undefined4 run(void)
 2 
 3 {
 4   int iVar1;
 5   char *__s;
 6   undefined4 extraout_EDX;
 7   
 8   setbuf(stdout,(char *)0x0);
 9   iVar1 = authenticate();
10   if (iVar1 == 0) {
11     __s = "Incorrect password";
12   }
13   else {
14     puts("Password accepted");
15     iVar1 = promptForTakeOff();
16     if (iVar1 != 0) {
17       do {
18         takeOff();
19         printf("You have arrived at %s\n",destination,extraout_EDX,extraout_EDX);
20         iVar1 = promptToLand();
21       } while (iVar1 == 0);
22       printf("Landing at %s\nThe local time is: ",destination,iVar1,iVar1);
23       system("date");
24       return 0;
25     }
26     __s = "OK, maybe next time";
27   }
28   puts(__s);
29   return 1;
30 }
```

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `flight/writeup/Flight.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/flight/writeup/Flight.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
