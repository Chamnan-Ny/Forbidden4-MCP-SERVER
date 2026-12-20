---
id: challenge-www2exec-dtors-fini-array-835d15
name: WWW2Exec - .dtors & .fini\ array
description: {% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section! {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers between the values ffffffff and 00000000. So if you just see those values, it means that there isn't 
category: pwn
triggers: [www2exec - .dtors .fini array, shellcode, unknown, www2exec, dtors, fini, array]
tools: [objdump, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-a2c1b721f351
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# WWW2Exec - .dtors & .fini\ array

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-a2c1b721f351.json` (`TECH-E94C1922EB250211`)
**Source validation:** `imported`

## When to use

- WWW2Exec - .dtors & .fini\ array
- shellcode
- Unknown

## Steps

### 1. .dtors

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section! {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers b

```bash
objdump -s -j .dtors /exec
rabin -s /exec | grep “__DTOR”
```

**Expected:** returns).

### 2. **.fini\_array**

Essentially this is a structure with functions that will be called before the program finishes, like .dtors. This is interesting if you can call your shellcode just jumping to an address, or in cases where you need to go back to main again to exploit the vulnerability a second time. Note that when a function from the .fini_array is executed it moves to the next one, so it won't be executed several time (preventing eternal loops), but also it'll only give you 1 execution of the function placed he

```bash
objdump -s -j .fini_array ./greeting

./greeting:     file format elf32-i386

Contents of section .fini_array:
 8049934 a0850408

#Put your address in 0x8049934
```

### 3. .dtors

{% hint style="danger" %} Nowadays is very weird to find a binary with a .dtors section. {% endhint %} The destructors are functions that are executed before program finishes (after the main function returns).\ The addresses to these functions are stored inside the .dtors section of the binary and therefore, if you manage to write the address to a shellcode in DTOR_END , that will be executed before the programs ends. Get the address of this section with: Usually you will find the DTOR markers b

```bash
objdump -s -j .dtors /exec
rabin -s /exec | grep “__DTOR”
```

**Expected:** returns).

### 4. **.fini\_array**

Essentially this is a structure with functions that will be called before the program finishes, like .dtors. This is interesting if you can call your shellcode just jumping to an address, or in cases where you need to go back to main again to exploit the vulnerability a second time. Note that this won't create an eternal loop because when you get back to main the canary will notice, the end of the stack might be corrupted and the function won't be recalled again. So with this you will be able to

```bash
objdump -s -j .fini_array ./greeting

./greeting:     file format elf32-i386

Contents of section .fini_array:
 8049934 a0850408

#Put your address in 0x8049934
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
