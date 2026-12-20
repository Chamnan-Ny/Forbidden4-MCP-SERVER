# moms touch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9A78DEFD486A01B`
> Repository: y011d4/defenit-ctf-2020-writeup
> Original path: rev/moms_touch/README.md
> Source: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/rev/moms_touch/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

アセンブリが理解できなかったので力技で解いた。radare2 で解析したところ、以下の関数部分で入力文字列 (=フラグ) が正しいかを判定している。 0x080487d4 以下でやられている計算が何に該当するのかがわからなかったのと、 rand が返す値を検証するのが面倒だったため、プログラムを実行して gdb をアタッチし、0x80492acや 0x8049144 に何の値が格納されているかをメモ。また、for loop 中に 0x08048812 にブレークポイントをはって、そのときの eax の値をメモした。プログラムに入力したフラグは当然適当なためブレークポイント後に普通に実行すると 0x08048819 で for loop から抜けてしまうため、 eip の値をいじることで if 文の分岐を無視した。 eax , ebp の値と 0x80492acや 0x8049144 あたりの値の xor を計算することで、フラグが求まる。 <REDACTED_FLAG>

## Concept

アセンブリが理解できなかったので力技で解いた。radare2 で解析したところ、以下の関数部分で入力文字列 (=フラグ) が正しいかを判定している。 0x080487d4 以下でやられている計算が何に該当するのかがわからなかったのと、 rand が返す値を検証するのが面倒だったため、プログラムを実行して gdb をアタッチし、0x80492acや 0x8049144 に何の値が格納されているかをメモ。また、for loop 中に 0x08048812 にブレークポイントをはって、そのときの eax の値をメモした。プログラムに入力したフラグは当然適当なためブレークポイント後に普通に実行すると 0x08048819 で for loop から抜けてしまうため、 eip の値をいじることで if 文の分岐を無視した。 eax , ebp の値と 0x80492acや 0x8049144 あたりの値の xor を計算することで、フラグが求まる。 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for moms touch and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Tools

python, gdb, radare2

## Phases

### analysis: Writeup

アセンブリが理解できなかったので力技で解いた。radare2 で解析したところ、以下の関数部分で入力文字列 (=フラグ) が正しいかを判定している。 0x080487d4 以下でやられている計算が何に該当するのかがわからなかったのと、 rand が返す値を検証するのが面倒だったため、プログラムを実行して gdb をアタッチし、0x80492acや 0x8049144 に何の値が格納されているかをメモ。また、for loop 中に 0x08048812 にブレークポイントをはって、そのときの eax の値をメモした。プログラムに入力したフラグは当然適当なためブレークポイント後に普通に実行すると 0x08048819 で for loop から抜けてしまうため、 eip の値をいじることで if 文の分岐を無視した。 eax , ebp の値と 0x80492acや 0x8049144 あたりの値の xor を計算することで、フラグが求まる。 <REDACTED_FLAG>

Documented artifact:
; assembly                                           | /* r2dec pseudo code output */
                                                         | /* momsTouch @ 0x80487a1 */
                                                         | #include 
                                                         |
    ; (fcn) fcn.080487a0 ()                              | int32_t fcn_080487a0 (int32_t arg_4h) {
    0x080487a0 push ebp                                  |
    0x080487a1 push ebx                                  |
    0x080487a2 push edi                                  |
    0x080487a3 push esi                                  |
    0x080487a4 sub esp, 0xc                              |
    0x080487a7 xor esi, esi                              |     esi = 0;
    0x080487a9 mov edi, dword [esp + 0x20]               |     edi = arg_4h;
    0x080487ad mov ebx, 0x80808081                       |     ebx = 0x80808081;
    0x080487b2 nop word cs:[eax + eax]                   |

### analysis: Writeup (command 2)

アセンブリが理解できなかったので力技で解いた。radare2 で解析したところ、以下の関数部分で入力文字列 (=フラグ) が正しいかを判定している。 0x080487d4 以下でやられている計算が何に該当するのかがわからなかったのと、 rand が返す値を検証するのが面倒だったため、プログラムを実行して gdb をアタッチし、0x80492acや 0x8049144 に何の値が格納されているかをメモ。また、for loop 中に 0x08048812 にブレークポイントをはって、そのときの eax の値をメモした。プログラムに入力したフラグは当然適当なためブレークポイント後に普通に実行すると 0x08048819 で for loop から抜けてしまうため、 eip の値をいじることで if 文の分岐を無視した。 eax , ebp の値と 0x80492acや 0x8049144 あたりの値の xor を計算することで、フラグが求まる。 <REDACTED_FLAG>

```python
result = []
for i in range(73):
    ebp = (memory[i] >> 4) | (memory[i] << 4)
    ebp %= 256
    eax = rand[i]
    result.append(chr(memory[eax] ^ memory[ebp] ^ data[i]))
print("".join(result))
```

## Source

- Repository: `y011d4/defenit-ctf-2020-writeup`
- Path: `rev/moms_touch/README.md`
- Commit: `b361c5fb0027fc9921fe7c1b5f7239579846c50f`
- URL: https://github.com/y011d4/defenit-ctf-2020-writeup/blob/b361c5fb0027fc9921fe7c1b5f7239579846c50f/rev/moms_touch/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
