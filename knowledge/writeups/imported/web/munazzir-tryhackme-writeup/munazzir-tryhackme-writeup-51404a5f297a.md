# BookStore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E69B7EA4E3F454E3`
> Repository: munazzir/Tryhackme-Writeup
> Original path: BookStore.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/BookStore.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

write-up for Tryhackme room bookstore Difficulty Level - Medium Start with Nmap scan then run gobuster on all ports go though the website and find the hidden hint, some are inside source view, which are So now we are aware of "/api/v1" vulnerable to LFI if we can read .bash\_history we can get PIN i try with "id" parameter it didn't work so need to FUZZ the parameter. with "show" parameter we can read the file. we got the PIN now we can unlock the console with is in port 5000, after unlock console we can get reverse shell. it is python interactive console you can use any python reverse shell code to get shell, you can find more command here.

## Concept

write-up for Tryhackme room bookstore Difficulty Level - Medium Start with Nmap scan then run gobuster on all ports go though the website and find the hidden hint, some are inside source view, which are So now we are aware of "/api/v1" vulnerable to LFI if we can read .bash\_history we can get PIN i try with "id" parameter it didn't work so need to FUZZ the parameter. with "show" parameter we can read the file. we got the PIN now we can unlock the console with is in port 5000, after unlock console we can get reverse shell. it is python interactive console you can use any python reverse shell code to get shell, you can find more command here.

## Objective

Reproduce the documented solution for BookStore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privilege Escalation
- Privilege Escalation (command 2)

## Tools

nmap, gobuster, python, file, ghidra

## Phases

### privilege_escalation: Privilege Escalation

we can see a binary in current folder also it is owned by root, if we can execute it without error can get root easily but problem is we don't know anything about it so download it to your local PC and analysis it using "Ghidra". if you don't have much knowledge about you can learn here. This is the most important detail about binary there are some hexadecimal we need to convert into decimal, you can do it here. if I'm correct we need to find the "local\_1c" XOR value, now we have all the detail

Documented artifact:
void main(void)

{
  long in_FS_OFFSET;
  uint local_1c;
  uint local_18;
  uint local_14;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  setuid(0);
  local_18 = 0x5db3;
  puts("What\'s The Magic Number?!");
  __isoc99_scanf(&DAT_001008ee,&local_1c);
  local_14 = local_1c ^ 0x1116 ^ local_18;
  if (local_14 == 0x5dcd21f4) {
    system("/bin/bash -p");
  }
  else {
    puts("Incorrect Try Harder");
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return;
}

### privilege_escalation: Privilege Escalation (command 2)

we can see a binary in current folder also it is owned by root, if we can execute it without error can get root easily but problem is we don't know anything about it so download it to your local PC and analysis it using "Ghidra". if you don't have much knowledge about you can learn here. This is the most important detail about binary there are some hexadecimal we need to convert into decimal, you can do it here. if I'm correct we need to find the "local\_1c" XOR value, now we have all the detail

Documented artifact:
local_14 = 0x5dcd21f4      =  1573724660
local_18 = 0x5db3          =  23987
         = 0x1116          =  4374

local_14 = local_1c ^ 0x1116 ^ 0x5db3

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `BookStore.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/BookStore.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
