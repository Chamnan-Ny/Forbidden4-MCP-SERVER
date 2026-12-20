# Warmup (RE, 397p, 63 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FED104F50849D10C`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/warmup_re/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/warmup_re/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for Warmup (RE, 397p, 63 solved).

## Concept

Public 2017 09 17 ekoparty write-up for Warmup (RE, 397p, 63 solved).

## Objective

Reproduce the documented solution for Warmup (RE, 397p, 63 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, gdb, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```asm
00000000004a171b         db  0x4f ; 'O'                                         ; DATA XREF=sub_4009d8+12
00000000004a171c         db  0x00 ; '.'
00000000004a171d         db  0x5f ; '_'                                         ; DATA XREF=sub_4009d8+36, sub_4009d8+276, sub_4009d8+300, sub_4009d8+396, sub_4009d8+564
00000000004a171e         db  0x00 ; '.'
00000000004a171f         db  0x75 ; 'u'                                         ; DATA XREF=sub_4009d8+60, sub_4009d8+588
00000000004a1720         db  0x00 ; '.'
00000000004a1721         db  0x74 ; 't'                                         ; DATA XREF=sub_4009d8+84, sub_4009d8+372
00000000004a1722         db  0x00 ; '.'
00000000004a1723         db  0x31 ; '1'                                         ; DATA XREF=sub_4009d8+108, sub_4009d8+228
00000000004a1724         db  0x00 ; '.'
00000000004a1725         db  0x7b ; '{'                                         ; DATA XREF=sub_4009d8+132
00000000004a1726         db  0x00 ; '.'
00000000004a1727         db  0x6a ; 'j'                                         ; DATA XREF=sub_4009d8+156
00000000004a1728         db  0x00 ; '.'
00000000004a1729         db  0x73 ; 's'                                         ; DATA XREF=sub_4009d8+180, sub_4009d8+252
00000000004a172a         db  0x00 ; '.'
00000000004a172b         db  0x68 ; 'h'                                         ; DATA XREF=sub_4009d8+204
00000000004a172c         db  0x00 ; '.'
00000000004a172d         db  0x3f ; '?'                                         ; DATA XREF=sub_4009d8+324
00000000004a172e         db  0x00 ; '.'
00000000004a172f         db  0x35 ; '5'                                         ; DATA XREF=sub_4009d8+348
00000000004a1730         db  0x00 ; '.'
00000000004a1731         db  0x34 ; '4'                                         ; DATA XREF=sub_4009d8+420, sub_4009d8+492
00000000004a1732         db  0x00 ; '.'
00000000004a1733         db  0x4b ; 'K'                                         ; DATA XREF=sub_4009d8+444
00000000004a1734         db  0x00 ; '.'
00000000004a1735         db  0x77 ; 'w'                                         ; DATA XREF=sub_4009d8+468
00000000004a1736         db  0x00 ; '.'
00000000004a1737         db  0x72 ; 'r'                                         ; DATA XREF=sub_4009d8+516
00000000004a1738         db  0x00 ; '.'
00000000004a1739         db  0x6d ; 'm'                                         ; DATA XREF=sub_4009d8+540
00000000004a173a         db  0x00 ; '.'
00000000004a173b         db  0x70 ; 'p'                                         ; DATA XREF=sub_4009d8+608
00000000004a173c         db  0x00 ; '.'
00000000004a173d         db  0x45 ; 'E'                                         ; DATA XREF=sub_4009d8+628
00000000004a173e         db  0x00 ; '.'
00000000004a173f         db  0x7d ; '}'                                         ; DATA XREF=sub_4009d8+648
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```asm
00000000004009dc         mov        eax, 0x6ccd62
00000000004009e1         movzx      edx, byte [rax]
00000000004009e4         mov        eax, 0x4a171b
00000000004009e9         movzx      eax, byte [rax]
00000000004009ec         cmp        dl, al
00000000004009ee         jne        loc_400d58

00000000004009f4         mov        eax, 0x6ccd72
00000000004009f9         movzx      edx, byte [rax]
00000000004009fc         mov        eax, 0x4a171d
0000000000400a01         movzx      eax, byte [rax]
0000000000400a04         cmp        dl, al
0000000000400a06         jne        loc_400d51

0000000000400a0c         mov        eax, 0x6ccd6d
0000000000400a11         movzx      edx, byte [rax]
0000000000400a14         mov        eax, 0x4a171f
0000000000400a19         movzx      eax, byte [rax]
0000000000400a1c         cmp        dl, al
0000000000400a1e         jne        loc_400d4a

0000000000400a24         mov        eax, 0x6ccd67
0000000000400a29         movzx      edx, byte [rax]
0000000000400a2c         mov        eax, 0x4a1721
0000000000400a31         movzx      eax, byte [rax]
0000000000400a34         cmp        dl, al
0000000000400a36         jne        loc_400d43

0000000000400a3c         mov        eax, 0x6ccd69
0000000000400a41         movzx      edx, byte [rax]
0000000000400a44         mov        eax, 0x4a1723
0000000000400a49         movzx      eax, byte [rax]
0000000000400a4c         cmp        dl, al
0000000000400a4e         jne        loc_400d3c
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import gdb
import codecs
import string

flag = []
gdb.execute("break *0x4009dc")
gdb.execute("r <<< $(echo 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')")
for i in range(28):
    for i in range(2):
        gdb.execute("n")
    addr = int(str(gdb.parse_and_eval("$eax")),16)
    for i in range(2):
        gdb.execute("n")
    value = chr(int(str(gdb.parse_and_eval("$eax")),16))
    flag.append((addr, value))
    gdb.execute("set $dl = $al")
    for i in range(2):
        gdb.execute("n")
gdb.execute("c")
flag = sorted(flag, key=lambda x: x[0])
print("".join([c[1] for c in flag]))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/warmup_re/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/warmup_re/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
