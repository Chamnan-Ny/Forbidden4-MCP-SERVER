# 01. netcat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8DA8A32B7BB24F9`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: pwn/netcat/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/netcat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Pwnable(pwn)の世界へようこそ！ pwnカテゴリでは、netcat(nc)と呼ばれるコマンドラインツールを利用して問題サーバとやり取りを行う形式が一般的です。 コマンドラインから nc と入力すると、通信を待ち受けているサーバにアクセスできます。 以下のコマンドを入力して、問題サーバとデータの送受信が確立されていることを確認してみましょう。 nc netcat-pwn.wanictf.org 9001

## Concept

Pwnable(pwn)の世界へようこそ！ pwnカテゴリでは、netcat(nc)と呼ばれるコマンドラインツールを利用して問題サーバとやり取りを行う形式が一般的です。 コマンドラインから nc と入力すると、通信を待ち受けているサーバにアクセスできます。 以下のコマンドを入力して、問題サーバとデータの送受信が確立されていることを確認してみましょう。 nc netcat-pwn.wanictf.org 9001

## Objective

Reproduce the documented solution for 01. netcat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

netcat, file

## Phases

### analysis: 解法

English ver. コマンドラインからnc netcat-pwn.wanictf.org 9001を入力すると以下のような画面が表示される。 最大100問出題される計算問題に3問連続で正解すればシェルが起動する。 シェルが起動したら、cat FLAGを入力する。 (catはファイルの中身を表示するコマンドです。) ファイル名はlsコマンドなどで確認できます。 Upon entering nc netcat-pwn.wanictf.org 9001 in the command line, it will be displayed as follow: If you correctly answer three consecutive calculation problems out of a maximum of 100 questions, the shell will be launched. Once the shell is launched, enter cat FLAG to display the flag. (cat is a command that displ

Documented artifact:
+-----------------------------------------+
| your score: 0, remaining 100 challenges |
+-----------------------------------------+

465 + 998 =

### analysis: 解法 (command 2)

English ver. コマンドラインからnc netcat-pwn.wanictf.org 9001を入力すると以下のような画面が表示される。 最大100問出題される計算問題に3問連続で正解すればシェルが起動する。 シェルが起動したら、cat FLAGを入力する。 (catはファイルの中身を表示するコマンドです。) ファイル名はlsコマンドなどで確認できます。 Upon entering nc netcat-pwn.wanictf.org 9001 in the command line, it will be displayed as follow: If you correctly answer three consecutive calculation problems out of a maximum of 100 questions, the shell will be launched. Once the shell is launched, enter cat FLAG to display the flag. (cat is a command that displ

Documented artifact:
+-----------------------------------------+
| your score: 0, remaining 100 challenges |
+-----------------------------------------+

465 + 998 =

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `pwn/netcat/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/pwn/netcat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
