# Package

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CAA980E12F9C5B3`
> Repository: Dvd848/CTFs
> Original path: 2019_KipodAfterFree/Package.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/Package.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019 KipodAfterFree
**Difficulty:** 

## Description

A package has arrived, come take it! An executable file was attached.

## Concept

A package has arrived, come take it! An executable file was attached.

## Objective

Reproduce the documented solution for Package and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, john, ghidra

## Phases

### exploitation: Solution

Let's start by running the executable: Looks like we need to find the correct username/password. Let's inspect the binary: This binary is compressed with UPX, we should extract it before trying to analyze it: Now we can open the file in Ghidra and view the decompiled output: The main function is pretty straightforward - the password must be equal to the result of _hashed("n9ain9ain9ai_n9aik9l"). Ghidra provides the full decompiled implementation of _hashed: We can take this code almost as-is and

```bash
E:\CTFs\kaf\Package>Package.exe
Hello, you have a package in the mail!
Please enter your details, inorder to take the package
Enter your name : test_name
Enter your password: <REDACTED_SECRET>
THIS IS NOT YOUR PACKAGE!!!
```

**Expected:** user@CTF_PC:/mnt/e/CTFs/kaf/Package$ file Package.exe
Package.exe: PE32 executable (console) Intel 80386, for MS Windows, UPX compressed

### exploitation: Solution (command 2)

Let's start by running the executable: Looks like we need to find the correct username/password. Let's inspect the binary: This binary is compressed with UPX, we should extract it before trying to analyze it: Now we can open the file in Ghidra and view the decompiled output: The main function is pretty straightforward - the password must be equal to the result of _hashed("n9ain9ain9ai_n9aik9l"). Ghidra provides the full decompiled implementation of _hashed: We can take this code almost as-is and

```bash
user@CTF_PC:/mnt/e/CTFs/kaf/Package$ upx -d Package.exe -oUnpackedPackage.exe
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2018
UPX 3.95        Markus Oberhumer, Laszlo Molnar & John Reiser   Aug 26th 2018

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
     43539 <-     27155   62.37%    win32/pe     UnpackedPackage.exe

Unpacked 1 file.
user@CTF_PC:/mnt/e/CTFs/kaf/Package$ file UnpackedPackage.exe
UnpackedPackage.exe: PE32 executable (console) Intel 80386, for MS Windows
```

**Expected:** user@CTF_PC:/mnt/e/CTFs/kaf/Package$ file Package.exe
Package.exe: PE32 executable (console) Intel 80386, for MS Windows, UPX compressed

### exploitation: Solution (command 3)

Let's start by running the executable: Looks like we need to find the correct username/password. Let's inspect the binary: This binary is compressed with UPX, we should extract it before trying to analyze it: Now we can open the file in Ghidra and view the decompiled output: The main function is pretty straightforward - the password must be equal to the result of _hashed("n9ain9ain9ai_n9aik9l"). Ghidra provides the full decompiled implementation of _hashed: We can take this code almost as-is and

```c
int __cdecl _main(int _Argc,char **_Argv,char **_Env)

{
  size_t input_length;
  char *_Str1;
  int iVar1;
  char password [21];
  char name [62];
  
  ___main();
  _puts("Hello, you have a package in the mail!");
  _puts("Please enter your details, inorder to take the package");
  _printf("Enter your name : ");
  _scanf("%s",name);
  input_length = _strlen(name);
  if (50 < input_length) {
    _printf("You reached the max length!");
                    /* WARNING: Subroutine does not return */
    _exit(0);
  }
  _printf("Enter your password: ");
  _scanf("%s",password);
  input_length = _strlen(password);
  password[input_length] = '\0';
  input_length = _strlen(password);
  if (50 < input_length) {
    _printf("You reached the max length!");
                    /* WARNING: Subroutine does not return */
    _exit(0);
  }
  _Str1 = _hashed((int)"n9ain9ain9ai_n9aik9l");
  iVar1 = _strncmp(_Str1,password,20);
  if (iVar1 == 0) {
    _printf("Enjoy your package!");
                    /* WARNING: Subroutine does not return */
    _exit(0);
  }
  _printf("THIS IS NOT YOUR PACKAGE!!!");
  return 0;
}
```

**Expected:** user@CTF_PC:/mnt/e/CTFs/kaf/Package$ file Package.exe
Package.exe: PE32 executable (console) Intel 80386, for MS Windows, UPX compressed

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_KipodAfterFree/Package.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/Package.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
