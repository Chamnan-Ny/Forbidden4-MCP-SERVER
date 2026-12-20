# OTP Implementation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE748CA73EF879EF`
> Repository: Dvd848/CTFs
> Original path: 2020_picoCTF_Mini/OTP_Implementation.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_picoCTF_Mini/OTP_Implementation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Yay reversing! A binary file and the following text file were attached:

## Concept

Yay reversing! A binary file and the following text file were attached:

## Objective

Reproduce the documented solution for OTP Implementation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, gdb, file, ghidra

## Phases

### exploitation: Solution

Let's run the attached binary: So we need to enter a key of some sort. What if we try the one provided in the text file? Still no luck. Let's open the file in Ghidra: We can see that we need to input a key of length 100, and that it is jumbled character by character, and eventually compared to a known result. Once we find the input that will be jumbled to match the predefined result, we should XOR it with the text file contents to get the flag. The program does not accept all possible characters

```bash
root@kali:/media/sf_CTFs/pico/OTP_Implementation# ./otp
USAGE: ./otp [KEY]
root@kali:/media/sf_CTFs/pico/OTP_Implementation# ./otp test
Invalid key!
```

**Expected:** root@kali:/media/sf_CTFs/pico/OTP_Implementation# ./otp 1fcb81cd1f6f1e12b429092e3647153b6c212772554ca004145b82367e1e6b7870827dc249a319601776f727434e6b6227d1
Invalid key!

### exploitation: Solution (command 2)

Let's run the attached binary: So we need to enter a key of some sort. What if we try the one provided in the text file? Still no luck. Let's open the file in Ghidra: We can see that we need to input a key of length 100, and that it is jumbled character by character, and eventually compared to a known result. Once we find the input that will be jumbled to match the predefined result, we should XOR it with the text file contents to get the flag. The program does not accept all possible characters

```c
undefined8 main(int argc,undefined8 *argv)
{
  byte bVar1;
  int iVar2;
  undefined8 status;
  ulong jumbled_char;
  long in_FS_OFFSET;
  int i;
  int j;
  char user_input [100];
  undefined local_84;
  char jumbled_input [104];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  if (argc > 7) >> 4;
        jumbled_input[0] = ((char)jumbled_char + bVar1 & 0xf) - bVar1;
      }
      else {
        jumbled_char = jumble(user_input[i]);
        iVar2 = (int)(char)jumbled_char + (int)jumbled_input[i + -1];
        bVar1 = (byte)(iVar2 >> 0x37);
        jumbled_input[i] = ((char)iVar2 + (bVar1 >> 4) & 0xf) - (bVar1 >> 4);
      }
      i = i + 1;
    }
    j = 0;
    while (j < i) {
      jumbled_input[j] = jumbled_input[j] + 'a';
      j = j + 1;
    }
    if (i == 100) {
      iVar2 = strncmp(jumbled_input,
                      "mlaebfkoibhoijfidblechbggcgldicegjbkcmolhdjihgmmieabohpdhjnciacbjjcnpcfaopigkpdfnoaknjlnlaohboimombk"
                      ,100);
      if (iVar2 == 0) {
        puts("You got the key, congrats! Now xor it with the flag!");
        status = 0;
        goto LAB_5555555549ea;
      }
    }
    puts("Invalid key!");
    status = 1;
  }
LAB_5555555549ea:
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return status;
}
```

**Expected:** root@kali:/media/sf_CTFs/pico/OTP_Implementation# ./otp 1fcb81cd1f6f1e12b429092e3647153b6c212772554ca004145b82367e1e6b7870827dc249a319601776f727434e6b6227d1
Invalid key!

### exploitation: Solution (command 3)

Let's run the attached binary: So we need to enter a key of some sort. What if we try the one provided in the text file? Still no luck. Let's open the file in Ghidra: We can see that we need to input a key of length 100, and that it is jumbled character by character, and eventually compared to a known result. Once we find the input that will be jumbled to match the predefined result, we should XOR it with the text file contents to get the flag. The program does not accept all possible characters

```c
undefined8 valid_char(char param_1)

{
  undefined8 uVar1;
  
  if ((param_1 < '0') || ('9' < param_1)) {
    if ((param_1 < 'a') || ('f' < param_1)) {
      uVar1 = 0;
    }
    else {
      uVar1 = 1;
    }
  }
  else {
    uVar1 = 1;
  }
  return uVar1;
}
```

**Expected:** root@kali:/media/sf_CTFs/pico/OTP_Implementation# ./otp 1fcb81cd1f6f1e12b429092e3647153b6c212772554ca004145b82367e1e6b7870827dc249a319601776f727434e6b6227d1
Invalid key!

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_picoCTF_Mini/OTP_Implementation.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_picoCTF_Mini/OTP_Implementation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
