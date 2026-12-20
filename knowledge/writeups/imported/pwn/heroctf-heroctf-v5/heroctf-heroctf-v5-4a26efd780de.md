# Impossible v2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53632585D2FDD447`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Pwn/Impossible_v2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Impossible_v2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Your colleague trolls you again by giving you an impossible challenge, betting $200 that, this time, you won't succeed. Show him that this impossible challenge is in fact easy! Format : <REDACTED_FLAG> Author : SoEasY

## Concept

Your colleague trolls you again by giving you an impossible challenge, betting $200 that, this time, you won't succeed. Show him that this impossible challenge is in fact easy! Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Impossible v2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)
- Flag

## Tools

python, pwntools, checksec, file

## Phases

### analysis: Write Up

First of all, let's check the binary: We have a x64 ELF with no PIE and partial RELRO. Let's execute it. So we have a message explaning that we have to met the condition AES_Encrypt(message, key) = 0xdeadbeefdeadbeefcafebabecafebabe, with an AES ECB 128 bits with a random key. By the way, keep in mind that we have two tries for our message (we can change it). Let's check the code in IDA. We can spot a vunlerability here: sprintf(message, buffer_message);. The user controls the formatter in sprin

```bash
file impossible_v2
impossible_v2: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e36b1c8c585d4fa7364767816e446322d00cd8d1, for GNU/Linux 3.2.0, not stripped

checksec impossible_v2
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Impossible_v2/impossible_v2'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
```

### analysis: Write Up (command 2)

First of all, let's check the binary: We have a x64 ELF with no PIE and partial RELRO. Let's execute it. So we have a message explaning that we have to met the condition AES_Encrypt(message, key) = 0xdeadbeefdeadbeefcafebabecafebabe, with an AES ECB 128 bits with a random key. By the way, keep in mind that we have two tries for our message (we can change it). Let's check the code in IDA. We can spot a vunlerability here: sprintf(message, buffer_message);. The user controls the formatter in sprin

```bash
./impossible_v2
I've implemented a 1-block AES ECB 128 cipher that uses a random key.
Try to give me a message such as AES_Encrypt(message, key) = 0xdeadbeefdeadbeefcafebabecafebabe.
(don't try too much, this is impossible).

Enter your message: AAAA
Do you want to change it ? (y/n) y
Enter your message (last chance): BBBB
So, this is your final message: 424242420a0000000000000000000000000000000000000000000000000000000000000000000000

Well, I guess you're not this smart :)
```

### analysis: Write Up (command 3)

First of all, let's check the binary: We have a x64 ELF with no PIE and partial RELRO. Let's execute it. So we have a message explaning that we have to met the condition AES_Encrypt(message, key) = 0xdeadbeefdeadbeefcafebabecafebabe, with an AES ECB 128 bits with a random key. By the way, keep in mind that we have two tries for our message (we can change it). Let's check the code in IDA. We can spot a vunlerability here: sprintf(message, buffer_message);. The user controls the formatter in sprin

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  char choice; // [rsp+3h] [rbp-3Dh]
  char c; // [rsp+3h] [rbp-3Dh]
  int i; // [rsp+4h] [rbp-3Ch]
  FILE *fd_random; // [rsp+8h] [rbp-38h]
  FILE *fd; // [rsp+8h] [rbp-38h]
  char buffer_message[40]; // [rsp+10h] [rbp-30h] BYREF
  unsigned __int64 stack_canary; // [rsp+38h] [rbp-8h]

  stack_canary = __readfsqword(0x28u);
  puts(
    "I've implemented a 1-block AES ECB 128 cipher that uses a random key.\n"
    "Try to give me a message such as AES_Encrypt(message, key) = 0xdeadbeefdeadbeefcafebabecafebabe.\n"
    "(don't try too much, this is impossible).\n");
  fflush(stdout);

  fd_random = fopen("/dev/urandom", "rb");
  fread(&key, 0x10uLL, 1uLL, fd_random);
  fclose(fd_random);

  printf("Enter your message: ");
  fflush(stdout);
  fgets(buffer_message, 40, stdin);

  sprintf(message, buffer_message);
  printf("Do you want to change it ? (y/n) ");
  fflush(stdout);

  choice = getc(stdin);
  getc(stdin);

  if ( choice == 'y' )
  {
    printf("Enter your message (last chance): ");
    fflush(stdout);
    fgets(buffer_message, 40, stdin);
    sprintf(message, buffer_message);
  }

  printf("So, this is your final message: ");
  for ( i = 0; i <= 39; ++i )
    printf("%02x", (unsigned __int8)message[i]);
  puts("\n");
  fflush(stdout);

  AES_Encrypt(message, &key);

  if ( !memcmp(message, expected, 0x10uLL) )
  {
    puts("WHAT ?! THIS IS IMPOSSIBLE !!!");
    fd = fopen("flag.txt", "r");
    while ( 1 )
    {
      c = getc(fd);
      if ( c == -1 )
        break;
      putchar(c);
    }
    fflush(stdout);
    fclose(fd);
  }
  else
  {
    puts("Well, I guess you're not this smart :)");
    fflush(stdout);
  }
  return 0;
}
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Pwn/Impossible_v2/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Impossible_v2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
