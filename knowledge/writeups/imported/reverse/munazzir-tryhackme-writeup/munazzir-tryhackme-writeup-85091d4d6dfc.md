# Reversing ELF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78AEF82041D0BCBF`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Reversing-ELF.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Reversing-ELF.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Reversing ELF ============= In this binary reversing will be using these tools, strings ltrace r2

## Concept

Reversing ELF ============= In this binary reversing will be using these tools, strings ltrace r2

## Objective

Reproduce the documented solution for Reversing ELF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- crackme3
- crackme4
- crackme6
- crackme6 (command 2)

## Tools

strings, cyberchef, radare2, ltrace

## Phases

### analysis: crackme3

this is also similer to earlier one so we can find it with strings command but it encoded with Base64 then decode base64 and enter the answer.

```bash
echo "ZjByX3kwdXJfNWVjMG5kX2xlNTVvbl91bmJhc2U2NF80bGxfN2gzXzdoMW5nNQ==" | base64 -d

f0r_y0ur_5ec0nd_le55on_unbase64_4ll_7h3_7h1ng5
```

### analysis: crackme4

when executed we can see this message. looks like we can't find the answer with strings command but we can try ltrace.

**Expected:** └─# ./crackme4          
Usage : ./crackme4 password
This time the string is hidden and we used strcmp

### analysis: crackme6

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef

```bash
r2 -d ./crackme6

aaa

afl
```

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test
            ; CALL XREF from sym.compare_pwd @ 0x4006e4
┌ 340: sym.my_secure_test (int64_t arg1);
│           ; var int64_t var_8h @ rbp-0x8
│           ; arg int64_t arg1 @ rdi
│           0x0040057d      55             push rbp
│           0x0040057e      4889e5         mov rbp, rsp
│           0x00400581      48897df8       mov qword [var_8h], rdi     ; arg1
│           0x00400585      488b45f8       mov rax, qword [var_8h]
│           0x00400589      0fb600         movzx eax, byte [rax]
│           0x0040058c      84c0           test al, al
│       ┌─ 0x0040059b      b8ffffffff     mov eax, 0xffffffff         ; -1
│      │┌─< 0

### analysis: crackme6 (command 2)

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef

Documented artifact:
│       │   0x00400735      b800000000     mov eax, 0
│       │   0x0040073a      e821fdffff     call sym.imp.printf         ; int printf(const char *format)
│      ┌── 0x00400741      488b45f0       mov rax, qword [var_10h]
│      │    0x00400745      4883c008       add rax, 8
│      │    0x00400749      488b00         mov rax, qword [rax]
│      │    0x0040074c      4889c7         mov rdi, rax
│      │    0x0040074f      e87dffffff     call sym.compare_pwd
│      │    ; CODE XREF from main @ 0x40073f
│      └──> 0x00400754      b800000000     mov eax, 0
│           0x00400759      c9             leave

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test
            ; CALL XREF from sym.compare_pwd @ 0x4006e4
┌ 340: sym.my_secure_test (int64_t arg1);
│           ; var int64_t var_8h @ rbp-0x8
│           ; arg int64_t arg1 @ rdi
│           0x0040057d      55             push rbp
│           0x0040057e      4889e5         mov rbp, rsp
│           0x00400581      48897df8       mov qword [var_8h], rdi     ; arg1
│           0x00400585      488b45f8       mov rax, qword [var_8h]
│           0x00400589      0fb600         movzx eax, byte [rax]
│           0x0040058c      84c0           test al, al
│       ┌─ 0x0040059b      b8ffffffff     mov eax, 0xffffffff         ; -1
│      │┌─< 0

### analysis: crackme6 (command 3)

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef

Documented artifact:
cmp al, 0x31
cmp al, 0x33
cmp al, 0x33
cmp al, 0x37
cmp al, 0x5f
cmp al, 0x70
cmp al, 0x77
cmp al, 0x64

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test
            ; CALL XREF from sym.compare_pwd @ 0x4006e4
┌ 340: sym.my_secure_test (int64_t arg1);
│           ; var int64_t var_8h @ rbp-0x8
│           ; arg int64_t arg1 @ rdi
│           0x0040057d      55             push rbp
│           0x0040057e      4889e5         mov rbp, rsp
│           0x00400581      48897df8       mov qword [var_8h], rdi     ; arg1
│           0x00400585      488b45f8       mov rax, qword [var_8h]
│           0x00400589      0fb600         movzx eax, byte [rax]
│           0x0040058c      84c0           test al, al
│       ┌─ 0x0040059b      b8ffffffff     mov eax, 0xffffffff         ; -1
│      │┌─< 0

### analysis: crackme8

Same as eariler use r2 Basic Command 1. r2 -d ./crackme8 2. aaa 3. afl 4. pdf @main When we print(pdf) main we can see same cmp also something new sym.imp.atoi. Little google search and found out about this library, So we know it expecting number, copy the hex from compare cmp eax, 0xcafef00d and convert it.

Documented artifact:
┌──(root💀kali)
└─# ./crackme8 3405705229
Access denied.
  
┌──(root💀kali)
└─# ./crackme8 -889262067
Access granted.
<REDACTED_FLAG>

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Reversing-ELF.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Reversing-ELF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
