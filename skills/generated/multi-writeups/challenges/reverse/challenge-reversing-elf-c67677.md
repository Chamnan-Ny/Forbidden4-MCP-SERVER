---
id: challenge-reversing-elf-c67677
name: Reversing ELF
description: Reversing ELF ============= In this binary reversing will be using these tools, strings ltrace r2
category: reverse
triggers: [reversing elf, dynamic_analysis, unknown, reversing, elf]
tools: [strings, cyberchef, radare2, ltrace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: munazzir-tryhackme-writeup-85091d4d6dfc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reversing ELF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-85091d4d6dfc.json` (`TECH-78AEF82041D0BCBF`)
**Source validation:** `imported`

## When to use

- Reversing ELF
- dynamic_analysis
- Unknown

## Steps

### 1. crackme3

this is also similer to earlier one so we can find it with strings command but it encoded with Base64 then decode base64 and enter the answer.

```bash
echo "ZjByX3kwdXJfNWVjMG5kX2xlNTVvbl91bmJhc2U2NF80bGxfN2gzXzdoMW5nNQ==" | base64 -d

f0r_y0ur_5ec0nd_le55on_unbase64_4ll_7h3_7h1ng5
```

### 2. crackme4

when executed we can see this message. looks like we can't find the answer with strings command but we can try ltrace.

**Expected:** └─# ./crackme4 Usage : ./crackme4 password This time the string is hidden and we used strcmp

### 3. crackme6

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef

```bash
r2 -d ./crackme6

aaa

afl
```

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test ; CALL XREF from sym.compare_pwd @ 0x4006e4 ┌ 340: sym.my_secure_test (int64_t arg1); │ ; var int64_t var_8h @ rbp-0x8 │ ; arg int64_t arg1 @ rdi │ 0x0040057d 55 push rbp │ 0x0040057e 4889e5 mov rbp, rsp │ 0x00400581 48897df8 mov qword [var_8h], rdi ; arg1 │ 0x00400585 488b45f8 mov rax, qword [var_8h] │ 0x00400589 0fb600 movzx eax, byte [rax] │ 0x0040058c 84c0 test al, al │ ┌─ 0x0040059b b8ffffffff mov eax, 0xffffffff ; -1 │ │┌─< 0

### 4. crackme6 (command 2)

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef Documented artifact: │ │ 0x00400735 b800000000 mov eax, 0 │ │ 0x0040073a e821fdffff call sym.imp.printf ; int printf(const char *format) │ ┌── 0x00400741 488b45f0 mov rax, qword [var_10h] │ │ 0x00400745 4883c008 add rax, 8 │ │ 0x00400749 488b00 mov rax, qword [rax] │ │ 0x0040074c 4889c7 mov rdi, rax │ │ 0x0040074f e87dffffff call sym.compare_pwd │ │ ; CODE XREF from main @ 0x40073f │ └──> 0x00400754 b800000000 mov eax, 0 │ 0x00400759 c9 leave

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test ; CALL XREF from sym.compare_pwd @ 0x4006e4 ┌ 340: sym.my_secure_test (int64_t arg1); │ ; var int64_t var_8h @ rbp-0x8 │ ; arg int64_t arg1 @ rdi │ 0x0040057d 55 push rbp │ 0x0040057e 4889e5 mov rbp, rsp │ 0x00400581 48897df8 mov qword [var_8h], rdi ; arg1 │ 0x00400585 488b45f8 mov rax, qword [var_8h] │ 0x00400589 0fb600 movzx eax, byte [rax] │ 0x0040058c 84c0 test al, al │ ┌─ 0x0040059b b8ffffffff mov eax, 0xffffffff ; -1 │ │┌─< 0

### 5. crackme6 (command 3)

This is different from others we can't get answer from strings or ltrace so now need to use r2 to start, there is main function we can find the answer in there. look at sys.compare_pwd it comparing password if we look furthr we can find answer. pdf @sym.compare_pwd In there sys.my_secure_test look interesting. pdf @sym.my_secure_test pay attention to cmp it compare the hex value, if we get each hex value and convert we get the answer. you can use CyberChef Documented artifact: cmp al, 0x31 cmp al, 0x33 cmp al, 0x33 cmp al, 0x37 cmp al, 0x5f cmp al, 0x70 cmp al, 0x77 cmp al, 0x64

**Expected:** [0x7f9f00410090]> pdf @sym.my_secure_test ; CALL XREF from sym.compare_pwd @ 0x4006e4 ┌ 340: sym.my_secure_test (int64_t arg1); │ ; var int64_t var_8h @ rbp-0x8 │ ; arg int64_t arg1 @ rdi │ 0x0040057d 55 push rbp │ 0x0040057e 4889e5 mov rbp, rsp │ 0x00400581 48897df8 mov qword [var_8h], rdi ; arg1 │ 0x00400585 488b45f8 mov rax, qword [var_8h] │ 0x00400589 0fb600 movzx eax, byte [rax] │ 0x0040058c 84c0 test al, al │ ┌─ 0x0040059b b8ffffffff mov eax, 0xffffffff ; -1 │ │┌─< 0

### 6. crackme8

Same as eariler use r2 Basic Command 1. r2 -d ./crackme8 2. aaa 3. afl 4. pdf @main When we print(pdf) main we can see same cmp also something new sym.imp.atoi. Little google search and found out about this library, So we know it expecting number, copy the hex from compare cmp eax, 0xcafef00d and convert it. Documented artifact: ┌──(root💀kali) └─# ./crackme8 3405705229 Access denied. ┌──(root💀kali) └─# ./crackme8 -889262067 Access granted. <REDACTED_FLAG>

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
