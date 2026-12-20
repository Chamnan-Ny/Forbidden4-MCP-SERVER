# 03. ret2win

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67CFBCC4AABFEEFE`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/ret2win/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/ret2win/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

プログラム内で新たに関数が呼ばれると、現在実行している命令へのポインタは一時的にスタック領域に保存されます。 スタック領域に退避した命令ポインタ(通称: リターンアドレス)を関数実行後に復元することで、関数を呼んだ直後からプログラムを継続することができます。 もし仮にリターンアドレスを書き換えることができれば、あなたはプログラム内の自由なアドレスにジャンプして命令を実行することができます。 main関数終了後に復元されるリターンアドレスをwin関数のアドレスに書き換えることで、シェルを取ることができるでしょうか？ nc ret2win-pwn.wanictf.org 9003 When a new function is called in a program, the pointer to the currently executing instruction is temporarily stored in the stack area. By restoring the instruction pointer, also known as the return address, that was saved in the stack area after the function call, the program can continue execution from where it left off immediately after the function call. If you were able to overwrite the return addres

## Concept

プログラム内で新たに関数が呼ばれると、現在実行している命令へのポインタは一時的にスタック領域に保存されます。 スタック領域に退避した命令ポインタ(通称: リターンアドレス)を関数実行後に復元することで、関数を呼んだ直後からプログラムを継続することができます。 もし仮にリターンアドレスを書き換えることができれば、あなたはプログラム内の自由なアドレスにジャンプして命令を実行することができます。 main関数終了後に復元されるリターンアドレスをwin関数のアドレスに書き換えることで、シェルを取ることができるでしょうか？ nc ret2win-pwn.wanictf.org 9003 When a new function is called in a program, the pointer to the currently executing instruction is temporarily stored in the stack area. By restoring the instruction pointer, also known as the return address, that was saved in the stack area after the function call, the program can continue execution from where it left off immediately after the function call. If you were able to overwrite the return addres

## Objective

Reproduce the documented solution for 03. ret2win and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- objdump
- Python3
- pip
- pwntools

## Tools

wget, netcat, python, pwntools, checksec, objdump, file

## Phases

### exfiltration: objdump

オブジェクトファイルや実行ファイルを調査するためのコマンド。

**Expected:** $ sudo apt install binutils

### analysis: Python3

In addition to writing exploit code, it is almost essential to install useful tools with pip.

**Expected:** $ sudo apt install python3

### analysis: pip

A tool to install Python packages. If it is not included when you install Python3, install it. If you do not have wget, install it with sudo apt install wget.

```bash
wget https://bootstrap.pypa.io/get-pip.py
python3 get-pip.py
```

### analysis: pwntools

A framework and library to solve pwn-category problems. Now let's delve into the specific steps to solve this challenge. To check the security mechanisms used, we can use checksec. Running it shows the following output: PIE stands for position-independent executable. If it is disabled (NO PIE), the address at which the executable is loaded will be fixed. The address of the win function can be determined by using objdump or other similar tools, which shows it to be 0x401369. By overwriting the re

```bash
pip install pwntools
```

**Expected:** shows the following output: PIE stands for position-independent executable.

### analysis: pwntools (command 2)

A framework and library to solve pwn-category problems. Now let's delve into the specific steps to solve this challenge. To check the security mechanisms used, we can use checksec. Running it shows the following output: PIE stands for position-independent executable. If it is disabled (NO PIE), the address at which the executable is loaded will be fixed. The address of the win function can be determined by using objdump or other similar tools, which shows it to be 0x401369. By overwriting the re

```bash
checksec chall

Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
```

**Expected:** shows the following output: PIE stands for position-independent executable.

### analysis: pwntools (command 3)

A framework and library to solve pwn-category problems. Now let's delve into the specific steps to solve this challenge. To check the security mechanisms used, we can use checksec. Running it shows the following output: PIE stands for position-independent executable. If it is disabled (NO PIE), the address at which the executable is loaded will be fixed. The address of the win function can be determined by using objdump or other similar tools, which shows it to be 0x401369. By overwriting the re

Documented artifact:
0000000000401369 :
$ objdump -D -j .text -M intel chall

                    .
                    .
0000000000401369 :
  401369:       f3 0f 1e fa             endbr64
  40136d:       55                      push   rbp
  40136e:       48 89 e5                mov    rbp,rsp
  401371:       48 31 c0                xor    rax,rax
  401374:       48 31 f6                xor    rsi,rsi  
                    .
                    .

**Expected:** shows the following output: PIE stands for position-independent executable.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/ret2win/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/ret2win/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
