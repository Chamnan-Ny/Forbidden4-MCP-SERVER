# sELF control v3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F072E62B3BE1AC7`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Reverse/sELF_control_v3/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/sELF_control_v3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

There are multiple problems in this ELF file... Patch it before execution to get the flag! Format : <REDACTED_FLAG> Author : SoEasY

## Concept

There are multiple problems in this ELF file... Patch it before execution to get the flag! Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for sELF control v3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, file

## Phases

### analysis: Write up

First of all, we can start by checking the get_flag file with the file command. We can see that our get_flag binary is marked as a shared object (ET_DYN) instead of an executable file (ET_EXEC), which means that it must be a PIE (Position Independant Executable) binary. Let's open it in IDA and check the main. Here we can see that the code will just check if qword_404058 == 0xDEADBEEFCAFEBABE and if so will call fflush_0 (????) of the fd created to open the file flag.txt. So, we have to check tw

```bash
file get_flag
get_flag: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=515c4a2fdab640d03bcb845713be1b508ac84be0, for GNU/Linux 3.2.0, stripped
```

### analysis: Write up (command 2)

First of all, we can start by checking the get_flag file with the file command. We can see that our get_flag binary is marked as a shared object (ET_DYN) instead of an executable file (ET_EXEC), which means that it must be a PIE (Position Independant Executable) binary. Let's open it in IDA and check the main. Here we can see that the code will just check if qword_404058 == 0xDEADBEEFCAFEBABE and if so will call fflush_0 (????) of the fd created to open the file flag.txt. So, we have to check tw

```c
__int64 __fastcall main(int a1, char **a2, char **a3)
{
  char v4; // [rsp+7h] [rbp-9h]
  FILE *stream; // [rsp+8h] [rbp-8h]

  stream = fopen("flag.txt", "r");
  if ( stream )
  {
    if ( qword_404058 == 0xDEADBEEFCAFEBABELL )
    {
      puts("[+] Here is your flag:");
      while ( 1 )
      {
        v4 = fflush_0(stream);
        if ( v4 == -1 )
          break;
        putchar(v4);
      }
      fflush(stdout);
      fclose(stream);
      return 0LL;
    }
    else
    {
      puts("[-] Unfortunatly, you're not allowed to get the flag :(");
      fflush(stdout);
      return 1LL;
    }
  }
  else
  {
    puts("[-] Flag not found. If this happens in remote, contact an admin.");
    fflush(stdout);
    return 1LL;
  }
}
```

### analysis: Write up (command 3)

First of all, we can start by checking the get_flag file with the file command. We can see that our get_flag binary is marked as a shared object (ET_DYN) instead of an executable file (ET_EXEC), which means that it must be a PIE (Position Independant Executable) binary. Let's open it in IDA and check the main. Here we can see that the code will just check if qword_404058 == 0xDEADBEEFCAFEBABE and if so will call fflush_0 (????) of the fd created to open the file flag.txt. So, we have to check tw

Documented artifact:
.text:0x4011F0    endbr64
.text:0x4011F4    push    0FFFFFFFFFFBFBFA8h
.text:0x4011F9    pop     rax
.text:0x4011FA    neg     rax
.text:0x4011FD    mov     rbx, 0DEADBEEFCAFEBABEh
.text:0x401207    mov     [rax], rbx
.text:0x40120A    xor     eax, eax
.text:0x40120C    retn

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Reverse/sELF_control_v3/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/sELF_control_v3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
