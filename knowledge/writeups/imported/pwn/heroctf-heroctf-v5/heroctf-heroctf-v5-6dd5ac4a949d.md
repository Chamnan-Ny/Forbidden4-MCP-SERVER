# Appointment Book

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EACFBE4F12CBB5B`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Pwn/Appointment_Book/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Appointment_Book/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Exploit this application to get the flag! Format : <REDACTED_FLAG> Author : SoEasY

## Concept

Exploit this application to get the flag! Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Appointment Book and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)
- Flag

## Tools

netcat, checksec, docker

## Phases

### analysis: Write Up

First of all, we can some informations about the binary: So we've got an x64 ELF with no RELRO (which mean the .got section is writable) and no PIE (wich a base address of 0x400000). Let's execute it. Alright so be have visibly 8 appointments slots that we can initialize with a date and a message. Let's check it in IDA. After reversing the create_appointment() function we can set an appointment_t structure like this. And the function looks like this: The appointments are structures stored in an

```bash
./appointment_book
========== Welcome to your appointment book. ==========

[LOCAL TIME] 2023-05-13 20:01:21

***** Select an option *****
1) List appointments
2) Add an appointment
3) Exit

Your choice: 2
[+] Enter the index of this appointment (0-7): 1
[+] Enter a date and time (YYYY-MM-DD HH:MM:SS): 2023-05-12 12:12:12
[+] Converted to UNIX timestamp using local timezone: 1683886332
[+] Enter an associated message (place, people, notes...): HeroCTF is coming

***** Select an option *****
1) List appointments
2) Add an appointment
3) Exit

Your choice: 1

[+] List of appointments:
- Appointment n°1:
	[NO APPOINTMENT]
- Appointment n°2:
	- Date: 2023-05-12 12:12:12
	- Message: HeroCTF is coming

- Appointment n°3:
	[NO APPOINTMENT]
- Appointment n°4:
	[NO APPOINTMENT]
- Appointment n°5:
	[NO APPOINTMENT]
- Appointment n°6:
	[NO APPOINTMENT]
- Appointment n°7:
	[NO APPOINTMENT]
- Appointment n°8:
	[NO APPOINTMENT]
```

**Expected:** $ appointment_book: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=9e05c313cee3802bec4ff1310d46c687c03ee62f, for GNU/Linux 3.2.0, not stripped

$ checksec ./appointment_book
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Appointment_Book/appointment_book'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
...
LOCAL:  [LOCAL TIME] 2023-05-13 20:29:38
REMOTE: [LOCAL TIME] 2023-05-13 18:32:16

### analysis: Write Up (command 2)

First of all, we can some informations about the binary: So we've got an x64 ELF with no RELRO (which mean the .got section is writable) and no PIE (wich a base address of 0x400000). Let's execute it. Alright so be have visibly 8 appointments slots that we can initialize with a date and a message. Let's check it in IDA. After reversing the create_appointment() function we can set an appointment_t structure like this. And the function looks like this: The appointments are structures stored in an

```c
int __cdecl __noreturn main(int argc, const char **argv, const char **envp)
{
  const char *time_now_str; // rax
  int choice; // [rsp+4h] [rbp-Ch]
  time_t time_now; // [rsp+8h] [rbp-8h]

  memset(&appointments, 0, 0x80uLL);
  puts("========== Welcome to your appointment book. ==========");
  time_now = time(0LL);
  time_now_str = (const char *)timestamp_to_date(time_now);
  printf("\n[LOCAL TIME] %s\n", time_now_str);
  fflush(stdout);
  while ( 1 )
  {
    choice = menu();
    if ( choice == 3 )
    {
      puts("\n[+] Good bye!");
      fflush(stdout);
      exit(1);
    }
    if ( choice > 3 )
    {
LABEL_10:
      puts("\n[-] Unknwon choice\n");
      fflush(stdout);
    }
    else if ( choice == 1 )
    {
      list_appointments();
    }
    else
    {
      if ( choice != 2 )
        goto LABEL_10;
      create_appointment();
    }
  }
}
```

**Expected:** $ appointment_book: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=9e05c313cee3802bec4ff1310d46c687c03ee62f, for GNU/Linux 3.2.0, not stripped

$ checksec ./appointment_book
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Appointment_Book/appointment_book'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
...
LOCAL:  [LOCAL TIME] 2023-05-13 20:29:38
REMOTE: [LOCAL TIME] 2023-05-13 18:32:16

### analysis: Write Up (command 3)

First of all, we can some informations about the binary: So we've got an x64 ELF with no RELRO (which mean the .got section is writable) and no PIE (wich a base address of 0x400000). Let's execute it. Alright so be have visibly 8 appointments slots that we can initialize with a date and a message. Let's check it in IDA. After reversing the create_appointment() function we can set an appointment_t structure like this. And the function looks like this: The appointments are structures stored in an

```c
00000000 appointment_t   struc ; (sizeof=0x10, mappedto_9)
00000000 timestamp       dq ?                    ; time_t
00000008 message         dq ?                    ; (char*)
00000010 appointment_t   ends
```

**Expected:** $ appointment_book: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=9e05c313cee3802bec4ff1310d46c687c03ee62f, for GNU/Linux 3.2.0, not stripped

$ checksec ./appointment_book
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Appointment_Book/appointment_book'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
...
LOCAL:  [LOCAL TIME] 2023-05-13 20:29:38
REMOTE: [LOCAL TIME] 2023-05-13 18:32:16

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Pwn/Appointment_Book/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Appointment_Book/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
