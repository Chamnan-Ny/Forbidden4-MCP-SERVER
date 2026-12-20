# 07. ret2libc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12C711CC94CB347F`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/ret2libc/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/ret2libc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** Unknown
**Difficulty:** 

## Description

バイナリ内のgadgetのみを使用してROPを組むのが困難な場合、Linuxの標準Cライブラリ(libc)内のgadgetや関数を利用することが効果的です。 nc ret2libc-pwn.wanictf.org 9007

## Concept

バイナリ内のgadgetのみを使用してROPを組むのが困難な場合、Linuxの標準Cライブラリ(libc)内のgadgetや関数を利用することが効果的です。 nc ret2libc-pwn.wanictf.org 9007

## Objective

Reproduce the documented solution for 07. ret2libc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

netcat, file

## Phases

### analysis: 解法

English ver. ROPを組んで system("/bin/sh")を成立させてシェルを起動する。 本問では、レジスタを任意に調整できるgadgetが用意されていない。 代わりに、実行ファイルと一緒に配布されているlibcを利用する。 Address space layout randomization (ASLR)が有効化されているため、libcがメモリ内のどこに配置されるかは実行毎に変化するが、libc内の関数やシンボルの相対アドレスは一定である。 main関数はlibc内の関数(本問ではlibc_start_call_main)から呼ばれる。 即ち書き換える以前のリターンアドレスを参照すればlibc内の任意のgadgetや関数のアドレスが計算できる。 例えば、スタックの初期状態が以下のとき、libcは0x7fcfa32a6000を先頭に読み出されていることが計算できる。 エクスプロイトコードはsolverの中にあります。 Construct a ROP chain to execute system("/bin/sh") and launch a shell. In th

Documented artifact:
#############################################
  #                stack state                #
  #############################################

                 hex           string
       +--------------------+----------+
 +0x00 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x08 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x10 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x18 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x20 | 0x0000000000000001 | ........ |
       +--------------------+----------+
 +0x28 | 0x00007fcfa32cfd90 | .....,.. | <- TARGET!!!
       +--------------------+----------+

**Expected:** return address before it was overwritten, it is possible to calculate the address of any gadget or function within libc.

### analysis: 解法 (command 2)

English ver. ROPを組んで system("/bin/sh")を成立させてシェルを起動する。 本問では、レジスタを任意に調整できるgadgetが用意されていない。 代わりに、実行ファイルと一緒に配布されているlibcを利用する。 Address space layout randomization (ASLR)が有効化されているため、libcがメモリ内のどこに配置されるかは実行毎に変化するが、libc内の関数やシンボルの相対アドレスは一定である。 main関数はlibc内の関数(本問ではlibc_start_call_main)から呼ばれる。 即ち書き換える以前のリターンアドレスを参照すればlibc内の任意のgadgetや関数のアドレスが計算できる。 例えば、スタックの初期状態が以下のとき、libcは0x7fcfa32a6000を先頭に読み出されていることが計算できる。 エクスプロイトコードはsolverの中にあります。 Construct a ROP chain to execute system("/bin/sh") and launch a shell. In th

Documented artifact:
#############################################
  #                stack state                #
  #############################################

                 hex           string
       +--------------------+----------+
 +0x00 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x08 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x10 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x18 | 0x0000000000000000 | ........ |
       +--------------------+----------+
 +0x20 | 0x0000000000000001 | ........ |
       +--------------------+----------+
 +0x28 | 0x00007fcfa32cfd90 | .....,.. | <- TARGET!!!
       +--------------------+----------+

**Expected:** return address before it was overwritten, it is possible to calculate the address of any gadget or function within libc.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/ret2libc/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/ret2libc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
