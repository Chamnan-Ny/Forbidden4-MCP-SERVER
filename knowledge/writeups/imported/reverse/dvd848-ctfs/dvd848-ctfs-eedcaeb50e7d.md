# B1ll Gat35

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4206C27D0ACB721C`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/B1ll_Gat35.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/B1ll_Gat35.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

This is a Windows reversing challenge. Let's start by running the executable: We need to provide the correct key in order to get the flag. Let's take a look at the main function's decompilation using Ghidra: We can see the calculation of the number of digits for the first request ("Input a number between 1 and 5 digits"), then some initialization using the number of digits and the least significant digit. Later, validate_key is called, and an appropriate string is printed according to the result. Since the next-level functions are a bit complicated to statically reverse, it's convenient to use a debugger side-by-side. x64dbg is a great choice. However, before starting to debug, it makes life

## Concept

This is a Windows reversing challenge. Let's start by running the executable: We need to provide the correct key in order to get the flag. Let's take a look at the main function's decompilation using Ghidra: We can see the calculation of the number of digits for the first request ("Input a number between 1 and 5 digits"), then some initialization using the number of digits and the least significant digit. Later, validate_key is called, and an appropriate string is printed according to the result. Since the next-level functions are a bit complicated to statically reverse, it's convenient to use a debugger side-by-side. x64dbg is a great choice. However, before starting to debug, it makes life

## Objective

Reproduce the documented solution for B1ll Gat35 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

file, ghidra, x64dbg

## Phases

### exploitation: Solution:

This is a Windows reversing challenge. Let's start by running the executable: We need to provide the correct key in order to get the flag. Let's take a look at the main function's decompilation using Ghidra: We can see the calculation of the number of digits for the first request ("Input a number between 1 and 5 digits"), then some initialization using the number of digits and the least significant digit. Later, validate_key is called, and an appropriate string is printed according to the result

```bash
E:\CTFs\pico\B1ll_Gat35>win-exec-1.exe
Input a number between 1 and 5 digits: 1
Initializing...
Enter the correct key to get the access codes: test
Incorrect key. Try again.
```

**Expected:** we see another interesting string in ecx: It now says "The key is: 4253360".

### exploitation: Solution: (command 2)

This is a Windows reversing challenge. Let's start by running the executable: We need to provide the correct key in order to get the flag. Let's take a look at the main function's decompilation using Ghidra: We can see the calculation of the number of digits for the first request ("Input a number between 1 and 5 digits"), then some initialization using the number of digits and the least significant digit. Later, validate_key is called, and an appropriate string is printed according to the result

```c
void main(void)
{
  int iVar1;
  FILE *pFVar2;
  uint uVar3;
  int user_input;
  int num_digits;
  char is_valid;
  char local_6c [100];
  uint local_8;
  
  local_8 = DAT_0047b174 ^ (uint)&stack0xfffffffc;
  _print(s_Input_a_number_between_1_and_5_d_0047b06c);
  _scanf(&DAT_0047b094,&user_input);
  num_digits = 1;
  while (9 < user_input) {
    num_digits = num_digits + 1;
    user_input = user_input / 10;
  }
                    /* user_input is now least significat digit of input */
  if (num_digits < 6) {
    _print(s_Initializing..._0047b0b4);
    initialize_key(user_input,num_digits);
    do {
      iVar1 = thunk_FUN_00415840();
    } while (iVar1 != 10);
    _print(s_Enter_the_correct_key_to_get_the_0047b0c8);
    pFVar2 = (FILE *)___acrt_iob_func(0);
    thunk_FUN_004157db(local_6c,100,pFVar2);
    uVar3 = validate_key(local_6c);
    is_valid = (char)uVar3;
    if (is_valid == '\0') {
      _print(s_Incorrect_key._Try_again._0047b0f8);
    }
    else {
      _print(s_Correct_input._Printing_flag:_0047b114);
      print_flag();
    }
  }
  else {
    _print(s_Number_too_big._Try_again._0047b098);
  }
  thunk_FUN_004084bf();
  return;
}
```

**Expected:** we see another interesting string in ecx: It now says "The key is: 4253360".

### exploitation: Solution: (command 3)

This is a Windows reversing challenge. Let's start by running the executable: We need to provide the correct key in order to get the flag. Let's take a look at the main function's decompilation using Ghidra: We can see the calculation of the number of digits for the first request ("Input a number between 1 and 5 digits"), then some initialization using the number of digits and the least significant digit. Later, validate_key is called, and an appropriate string is printed according to the result

Documented artifact:
00408040 | 55                       | push ebp                                           |
00408041 | 8BEC                     | mov ebp,esp                                        |
00408043 | 83EC 74                  | sub esp,74                                         |
00408046 | A1 74B14700              | mov eax,dword ptr ds:[47B174]                      | eax:"The key is: 425"
0040804B | 33C5                     | xor eax,ebp                                        |
0040804D | 8945 FC                  | mov dword ptr ss:[ebp-4],eax                       |
00408050 | 68 6CB04700              | push win-exec-1-noaslr.47B06C                      | 47B06C:"Input a number between 1 and 5 digits: "
00408055 | E8 0B94FFFF              | call win-exec-1-noaslr.401465                      |
0040805A | 83C4 04                  | add esp,4                                          |
0040805D | 8D45 8C                  | lea eax,dword ptr ss:[ebp-74]

**Expected:** we see another interesting string in ecx: It now says "The key is: 4253360".

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/B1ll_Gat35.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/B1ll_Gat35.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
