# 02. only once

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F277FAC7BE8CE41E`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/only_once/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/only_once/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

計算問題に3問連続正解したら、ご褒美にシェルをプレゼント！ あれ？1問しか出題されないぞ！？ nc only-once-pwn.wanictf.org 9002

## Concept

計算問題に3問連続正解したら、ご褒美にシェルをプレゼント！ あれ？1問しか出題されないぞ！？ nc only-once-pwn.wanictf.org 9002

## Objective

Reproduce the documented solution for 02. only once and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)
- 解法 (command 3)

## Tools

netcat

## Phases

### analysis: 解法

English ver. Buffer Overflowで局所変数を書き換える。 問題サーバに接続すると、以下のような画面が表示される。 シェルを起動するためには少なくとも3つの計算問題に挑戦する必要があるが、最初から残り問題数が1つしかない。 どうしたものか... 本問では、bufを最大8バイトの文字配列として宣言して scanf("%8s", buf)している。 その後 atoi(buf)で入力文字列を整数型として解釈する。 一見すると問題なさそうに見えるが、実際の scanf("%8s", buf)の動作は改行が入力されるまで最大8バイトの文字入力を受け付けた後にNULL終端を行うというもの。 改行を除いて8バイト以上の入力を与えるとNULL文字がbufの境界を破って書き込まれてしまう (いわゆるoff-by-one-null error)。 scanfをcallする直前のスタックは以下のような状態になっている。 Off-by-one-null errorが生じると変数 challの最下位バイトが 0x00に書き換えらる。 challは残り挑戦回数を格納するint型の変数で、1

Documented artifact:
+---------------------------------------+
| your score: 0, remaining 1 challenges |
+---------------------------------------+

662 + 359 =

### analysis: 解法 (command 2)

English ver. Buffer Overflowで局所変数を書き換える。 問題サーバに接続すると、以下のような画面が表示される。 シェルを起動するためには少なくとも3つの計算問題に挑戦する必要があるが、最初から残り問題数が1つしかない。 どうしたものか... 本問では、bufを最大8バイトの文字配列として宣言して scanf("%8s", buf)している。 その後 atoi(buf)で入力文字列を整数型として解釈する。 一見すると問題なさそうに見えるが、実際の scanf("%8s", buf)の動作は改行が入力されるまで最大8バイトの文字入力を受け付けた後にNULL終端を行うというもの。 改行を除いて8バイト以上の入力を与えるとNULL文字がbufの境界を破って書き込まれてしまう (いわゆるoff-by-one-null error)。 scanfをcallする直前のスタックは以下のような状態になっている。 Off-by-one-null errorが生じると変数 challの最下位バイトが 0x00に書き換えらる。 challは残り挑戦回数を格納するint型の変数で、1

Documented artifact:
+---------------+ <- rsp
+0x00 |    (blank)    |
      +---------------+
+0x08 |      buf      |
      +---------------+
+0x10 | score | chall |
      +---------------+
+0x18 |   x   |   y   |
      +---------------+
  :

### analysis: 解法 (command 3)

English ver. Buffer Overflowで局所変数を書き換える。 問題サーバに接続すると、以下のような画面が表示される。 シェルを起動するためには少なくとも3つの計算問題に挑戦する必要があるが、最初から残り問題数が1つしかない。 どうしたものか... 本問では、bufを最大8バイトの文字配列として宣言して scanf("%8s", buf)している。 その後 atoi(buf)で入力文字列を整数型として解釈する。 一見すると問題なさそうに見えるが、実際の scanf("%8s", buf)の動作は改行が入力されるまで最大8バイトの文字入力を受け付けた後にNULL終端を行うというもの。 改行を除いて8バイト以上の入力を与えるとNULL文字がbufの境界を破って書き込まれてしまう (いわゆるoff-by-one-null error)。 scanfをcallする直前のスタックは以下のような状態になっている。 Off-by-one-null errorが生じると変数 challの最下位バイトが 0x00に書き換えらる。 challは残り挑戦回数を格納するint型の変数で、1

Documented artifact:
+---------------------------------------+
| your score: 0, remaining 1 challenges |
+---------------------------------------+

662 + 359 =

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/only_once/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/only_once/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
