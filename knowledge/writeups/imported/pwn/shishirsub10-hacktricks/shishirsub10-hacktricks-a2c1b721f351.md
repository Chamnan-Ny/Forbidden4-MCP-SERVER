# WWW2Exec - .dtors & .fini\ array

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E94C1922EB250211`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/arbitrary-write-2-exec/www2exec-.dtors-and-.fini_array.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/arbitrary-write-2-exec/www2exec-.dtors-and-.fini_array.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section! {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers between the values ffffffff and 00000000. So if you just see those values, it means that there isn't any function registered. So overwrite the 00000000 with the address to the shellcode to execute it.

## Concept

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section! {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers between the values ffffffff and 00000000. So if you just see those values, it means that there isn't any function registered. So overwrite the 00000000 with the address to the shellcode to execute it.

## Objective

Reproduce the documented solution for WWW2Exec - .dtors & .fini\ array and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- .dtors
- .fini\_array

## Tools

objdump, file

## Phases

### analysis: .dtors

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section! {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers b

```bash
objdump -s -j .dtors /exec
rabin -s /exec | grep “__DTOR”
```

**Expected:** returns).

### analysis: **.fini\_array**

Essentially this is a structure with functions that will be called before the program finishes, like .dtors. This is interesting if you can call your shellcode just jumping to an address, or in cases where you need to go back to main again to exploit the vulnerability a second time. Note that when a function from the .fini_array is executed it moves to the next one, so it won't be executed several time (preventing eternal loops), but also it'll only give you 1 execution of the function placed he

```bash
objdump -s -j .fini_array ./greeting

./greeting:     file format elf32-i386

Contents of section .fini_array:
 8049934 a0850408

#Put your address in 0x8049934
```

### analysis: .dtors

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section. {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers b

```bash
objdump -s -j .dtors /exec
rabin -s /exec | grep “__DTOR”
```

**Expected:** returns).

### analysis: **.fini\_array**

Essentially this is a structure with functions that will be called before the program finishes, like .dtors. This is interesting if you can call your shellcode just jumping to an address, or in cases where you need to go back to main again to exploit the vulnerability a second time. Note that this won't create an eternal loop because when you get back to main the canary will notice, the end of the stack might be corrupted and the function won't be recalled again. So with this you will be able to

```bash
objdump -s -j .fini_array ./greeting

./greeting:     file format elf32-i386

Contents of section .fini_array:
 8049934 a0850408

#Put your address in 0x8049934
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/arbitrary-write-2-exec/www2exec-.dtors-and-.fini_array.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/arbitrary-write-2-exec/www2exec-.dtors-and-.fini_array.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/reversing-and-exploiting/linux-exploiting-basic-esp/arbitrary-write-2-exec/aws2exec-.dtors-and-.fini_array.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
