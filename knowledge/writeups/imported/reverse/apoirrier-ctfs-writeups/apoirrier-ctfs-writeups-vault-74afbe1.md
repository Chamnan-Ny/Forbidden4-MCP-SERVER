# Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB8E02E7DB21557D`
> Repository: apoirrier/CTFs-writeups
> Original path: TAMUCTF2020/Reversing/Vault.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Reversing/Vault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TAMUCTF 2020
**Difficulty:** 

## Description

Let's reverse the code using Ghidra. So we have an hex string defined in s1, then it is deobfuscated with the deobfuscate method. Then we need to enter the deobfuscated string. Instead of trying to reverse the method, I can just use GDB to call the method, and show the string. Launching GDB with gdb vault, I disassemble the main function (disas main) and set a breakpoint after the deobfuscate function (b* 0x...). Then I run the program (r) and when the breakpoint is reached, I just show the content of s1 (which address is currently in the rax register): x/s $rax. Flag:

## Concept

Reproduce the documented solution for Vault and recover the flag.

## Objective

Reproduce the documented solution for Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

gdb, ghidra

## Phases

### exploitation: Solution

Let's reverse the code using Ghidra. So we have an hex string defined in s1, then it is deobfuscated with the deobfuscate method. Then we need to enter the deobfuscated string. Instead of trying to reverse the method, I can just use GDB to call the method, and show the string. Launching GDB with gdb vault, I disassemble the main function (disas main) and set a breakpoint after the deobfuscate function (b* 0x...). Then I run the program (r) and when the breakpoint is reached, I just show the cont

```c
undefined8 main(void)
{
  int iVar1;
  undefined8 *__s1;
  char *__s;
  
  __s1 = (undefined8 *)malloc(0x1a);
  *__s1 = 0x7e394c2f38323434;
  __s1[1] = 0x54834c1f7b783a78;
  __s1[2] = 0x2f72857884842928;
  *(undefined2 *)(__s1 + 3) = 0x7667;
  *(undefined *)((long)__s1 + 0x1a) = 0;
  deobfuscate(__s1);
  __s = (char *)malloc(0x1b);
  printf("%s","Enter password: ");
  fgets(__s,0x1b,stdin);
  iVar1 = strcmp((char *)__s1,__s);
  if (iVar1 == 0) {
    puts("Correct!  That\'s the password!");
  }
  else {
    puts("Sorry, that isn\'t the right password.");
  }
  return 0;
}
```

**Expected:** show the string.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TAMUCTF2020/Reversing/Vault.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TAMUCTF2020/Reversing/Vault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
