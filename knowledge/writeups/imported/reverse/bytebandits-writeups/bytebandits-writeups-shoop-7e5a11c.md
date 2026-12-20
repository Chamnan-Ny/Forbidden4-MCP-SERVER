# Shoop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71DDF882F205B89B`
> Repository: ByteBandits/writeups
> Original path: tu-ctf-2018/reverse/shoop/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tu-ctf-2018/reverse/shoop/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Tu CTF 2018
**Difficulty:** 

## Description

Public tu ctf 2018 write-up for Shoop.

## Concept

Reproduce the documented solution for Shoop and recover the flag.

## Objective

Reproduce the documented solution for Shoop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gdb, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
vagrant@amy:~/share/shoop$ file shoop
shoop: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=2569da7d2c1014488a9a5fad953f7e6d1791125e, not stripped
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [0x00000990]> pdf
┌ (fcn) main 518

...

│       ┌─ 0x00000a4d      8b45f0         mov eax, dword [nbyte]
│      ╎│   0x00000a50      2b45fc         sub eax, dword [local_4h]
│      ╎│   0x00000a53      4898           cdqe
│      ╎│   0x00000a55      488d50ff       lea rdx, [rax - 1]
│      ╎│   0x00000a59      488b45e0       mov rax, qword [s2]
│      ╎│   0x00000a5d      4801c2         add rdx, rax                ; '#'
│      ╎│   0x00000a60      8b45fc         mov eax, dword [local_4h]
│      ╎│   0x00000a63      4863c8         movsxd rcx, eax
│      ╎│   0x00000a66      488b45e8       mov rax, qword [buf]
│      ╎│   0x00000a6a      4801c8         add rax, rcx                ; '&'
│      ╎│   0x00000a6d      0fb600         movzx eax, byte [rax]
│      ╎│   0x00000a70      8802           mov byte [rdx], al
│      ╎│   0x00000a72      836dfc01       sub dword [local_4h], 1
│      ╎│   ; CODE XREF from main (0xa4b)
│      ╎└─> 0x00000a76      837dfc00       cmp dword [local_4h], 0
│      └──< 0x00000a7a      79d1           jns 0xa4d
│           0x00000a7c      8b45f0         mov eax, dw

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
char s[21] = (char*)malloc(21);
char t[21] = (char*)malloc(21);

read(s, 0, 21);

for (int i = 20; i >= 0; i--)
    t[20-i] = s[i];

for (int i = 0; i < 21; i++)
    s[j] -= 5;

for (int i = 0; i < 21; i++)
    t[i] = s[(i + 10) % 21];

if (!memcmp(t, "jmt_j]tm`q`t_j]mpjtf^", 21))
    //print flag
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
ans = 'jmt_j]tm`q`t_j]mpjtf^'
ans = map(lambda x: chr(ord(x) + 5), ans)

s = ['' for i in range(len(ans))]

for i in range(len(ans)):
    j = (i - 10) % 21
    s[i] = ans[j]

print ''.join(s)[::-1]

# everybodyrockyourbody
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `tu-ctf-2018/reverse/shoop/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/tu-ctf-2018/reverse/shoop/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
