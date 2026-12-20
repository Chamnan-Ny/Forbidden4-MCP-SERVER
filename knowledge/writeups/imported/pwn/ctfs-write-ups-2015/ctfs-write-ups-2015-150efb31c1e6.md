# DEF CON Qualifier 2015: babyecho

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A20A7364752F86A`
> Repository: ctfs/write-ups-2015
> Original path: defcon-qualifier-ctf-2015/babys-first/babyecho/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/defcon-qualifier-ctf-2015/babys-first/babyecho/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** DEF CON Qualifier CTF 2015
**Difficulty:** 

## Description

by boogy _This write-up is made by boogy of the on_est_pas_contents CTF team._ The binary is 32bit and striped: I'll not paste all the functions here to save some space but here is the function which is important to us, that prints the user input: So how do we bypass the 13 bytes restriction and change it to the maximum size 1023? Well with format strings you have a write what where condition. After some gdb foo we can see the stack layout: So the stack looks like this: %1$x -> 0xd %2$x -> 0xa %3$x -> 0x0 %4$x -> 0xd %5$x -> pointer to our buffer (first char in "AAAA" on the stack) %6$x -> 0x0 %7$x -> start of our input "AAAA" We can see this in gdb: Here is the final exploit: Running the ex

## Concept

by boogy _This write-up is made by boogy of the on_est_pas_contents CTF team._ The binary is 32bit and striped: I'll not paste all the functions here to save some space but here is the function which is important to us, that prints the user input: So how do we bypass the 13 bytes restriction and change it to the maximum size 1023? Well with format strings you have a write what where condition. After some gdb foo we can see the stack layout: So the stack looks like this: %1$x -> 0xd %2$x -> 0xa %3$x -> 0x0 %4$x -> 0xd %5$x -> pointer to our buffer (first char in "AAAA" on the stack) %6$x -> 0x0 %7$x -> start of our input "AAAA" We can see this in gdb: Here is the final exploit: Running the ex

## Objective

Reproduce the documented solution for DEF CON Qualifier 2015: babyecho and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, pwntools, gdb, strings, file

## Phases

### analysis: Write-up

by boogy _This write-up is made by boogy of the on_est_pas_contents CTF team._ The binary is 32bit and striped: I'll not paste all the functions here to save some space but here is the function which is important to us, that prints the user input: So how do we bypass the 13 bytes restriction and change it to the maximum size 1023? Well with format strings you have a write what where condition. After some gdb foo we can see the stack layout: So the stack looks like this: %1$x -> 0xd %2$x -> 0xa %

```bash
file babyecho_eb11fdf6e40236b1a37b7974c53b6c3d
babyecho_eb11fdf6e40236b1a37b7974c53b6c3d: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), statically linked, for GNU/Linux 2.6.24, BuildID[sha1]=c9a66685159ad72bd157b521f05a85e2e427f5ee, stripped
```

**Expected:** [+] Opening connection to localhost on port 1338: Done
[*] Reading 13 bytes
[*] Buffer is at 0xffb3d4ec
[*] Reading 13 bytes
[*] Reading 1023 bytes
[*] Sending payload
[*] Switching to interactive mode
...
$ cat /home/babyecho/flag
The flag is: 1s 1s th3r3 th3r3 @n @n 3ch0 3ch0 1n 1n h3r3 h3r3? 3uoiw!T0*%

### analysis: Write-up (command 2)

by boogy _This write-up is made by boogy of the on_est_pas_contents CTF team._ The binary is 32bit and striped: I'll not paste all the functions here to save some space but here is the function which is important to us, that prints the user input: So how do we bypass the 13 bytes restriction and change it to the maximum size 1023? Well with format strings you have a write what where condition. After some gdb foo we can see the stack layout: So the stack looks like this: %1$x -> 0xd %2$x -> 0xa %

```bash
./babyecho_eb11fdf6e40236b1a37b7974c53b6c3d
Reading 13 bytes
AAAA
AAAA
./babyecho_eb11fdf6e40236b1a37b7974c53b6c3d
Reading 13 bytes
%p%p%p%p
0xd0xa(nil)0xd
```

**Expected:** [+] Opening connection to localhost on port 1338: Done
[*] Reading 13 bytes
[*] Buffer is at 0xffb3d4ec
[*] Reading 13 bytes
[*] Reading 1023 bytes
[*] Sending payload
[*] Switching to interactive mode
...
$ cat /home/babyecho/flag
The flag is: 1s 1s th3r3 th3r3 @n @n 3ch0 3ch0 1n 1n h3r3 h3r3? 3uoiw!T0*%

### analysis: Write-up (command 3)

by boogy _This write-up is made by boogy of the on_est_pas_contents CTF team._ The binary is 32bit and striped: I'll not paste all the functions here to save some space but here is the function which is important to us, that prints the user input: So how do we bypass the 13 bytes restriction and change it to the maximum size 1023? Well with format strings you have a write what where condition. After some gdb foo we can see the stack layout: So the stack looks like this: %1$x -> 0xd %2$x -> 0xa %

```c
int __usercall sub_8048F3C@(int a1@)
{
  int v1; // ecx@1
  signed int buffer_max_length; // eax@2
  int v3; // ecx@4
  int buffer_length; // [sp+10h] [bp-410h]@1
  int v7; // [sp+1Ch] [bp-404h]@4
  int v8; // [sp+41Ch] [bp-4h]@1

  v8 = *MK_FP(__GS__, 20);
  buffer_length = 13;                           // default buffer length is 13 bytes
  sub_804FC40(off_80EA4C0, 0, 2, 0);
  sub_804DE70(14, sub_8048EB1);
  sub_806CB50(v1, a1);
  while ( 1 )
  {
    buffer_max_length = 1023;                   // maximum length for the buffer
    if ( buffer_length <= 1023 )
      buffer_max_length = buffer_length;
    buffer_length = buffer_max_length;
    sub_804F560("Reading %d bytes\n", buffer_max_length);
    sub_8048E24((int)&v7, buffer_length, 10);
    sub_8048ECF((int)&v7);
    sub_804F560((const char *)&v7);
    sub_804FDE0(10);
    sub_806CB50(v3, a1);
  }
}
```

**Expected:** [+] Opening connection to localhost on port 1338: Done
[*] Reading 13 bytes
[*] Buffer is at 0xffb3d4ec
[*] Reading 13 bytes
[*] Reading 1023 bytes
[*] Sending payload
[*] Switching to interactive mode
...
$ cat /home/babyecho/flag
The flag is: 1s 1s th3r3 th3r3 @n @n 3ch0 3ch0 1n 1n h3r3 h3r3? 3uoiw!T0*%

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `defcon-qualifier-ctf-2015/babys-first/babyecho/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/defcon-qualifier-ctf-2015/babys-first/babyecho/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
