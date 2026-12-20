# BabyMIPS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F7A12E7459E06DC`
> Repository: apoirrier/CTFs-writeups
> Original path: UTCTF2020/babymips.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/babymips.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** UTCTF 2020
**Difficulty:** 

## Description

What's the flag? Attached is a binary file

## Concept

Reproduce the documented solution for BabyMIPS and recover the flag.

## Objective

Reproduce the documented solution for BabyMIPS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, ghidra

## Phases

### exploitation: Solution

Using Ghidra to reverse the binary file, we obtain the following code for main: Meaning the flag is encoded in memory at address UNK_004015f4, the main function asks the user to enter a string, and calls FUN_00401164 with the first argument being the encoded flag and the second argument what the user entered. Code for FUN_00401164: The flag has size 0x4e = 78 characters, and the function prints correct only if for every character: (by convention, the addition has higher priority then XOR). We ca

```c
undefined4 main(void)

{
  basic_ostream *this;
  basic_string,std--allocator> abStack152 [24];
  basic_string,std--allocator> abStack128 [24];
  undefined auStack104 [84];
  int iStack20;
  
  iStack20 = __stack_chk_guard;
  basic_string();
                    /* try { // try from 00400e44 to 00400edb has its CatchHandler @ 00400f80 */
  this = operator>((basic_ostream *)&cout,"enter the flag");
  operator>*)this,endl>);
  operator>>,std--allocator>
            ((basic_istream *)&cin,(basic_string *)abStack152);
  memcpy(auStack104,&UNK_004015f4,0x54);
  basic_string((basic_string *)abStack128);
                    /* try { // try from 00400ef0 to 00400ef7 has its CatchHandler @ 00400f54 */
  FUN_00401164(auStack104,abStack128);
  ~basic_string(abStack128);
  ~basic_string(abStack152);
  if (iStack20 != __stack_chk_guard) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}
```

### exploitation: Solution (command 2)

Using Ghidra to reverse the binary file, we obtain the following code for main: Meaning the flag is encoded in memory at address UNK_004015f4, the main function asks the user to enter a string, and calls FUN_00401164 with the first argument being the encoded flag and the second argument what the user entered. Code for FUN_00401164: The flag has size 0x4e = 78 characters, and the function prints correct only if for every character: (by convention, the addition has higher priority then XOR). We ca

```c
void FUN_00401164(int param_1,
                 basic_string,std--allocator> *param_2)

{
  int iVar1;
  basic_ostream *this;
  uint uVar2;
  char *pcVar3;
  uint uStack20;
  
  iVar1 = size();
  if (iVar1 == 0x4e) {
    uStack20 = 0;
    while (uVar2 = size(), uStack20 >((basic_ostream *)&cout,"incorrect");
        operator> *)this,
                   endl>);
        return;
      }
      uStack20 = uStack20 + 1;
    }
    this = operator>((basic_ostream *)&cout,"correct!");
    operator>*)this,endl>)
    ;
  }
  else {
    this = operator>((basic_ostream *)&cout,"incorrect");
    operator>*)this,endl>)
    ;
  }
  return;
}
```

### exploitation: Solution (command 3)

Using Ghidra to reverse the binary file, we obtain the following code for main: Meaning the flag is encoded in memory at address UNK_004015f4, the main function asks the user to enter a string, and calls FUN_00401164 with the first argument being the encoded flag and the second argument what the user entered. Code for FUN_00401164: The flag has size 0x4e = 78 characters, and the function prints correct only if for every character: (by convention, the addition has higher priority then XOR). We ca

```c
userInput[i] XOR (i + 0x17) == encoded_flag[i]
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `UTCTF2020/babymips.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/babymips.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
