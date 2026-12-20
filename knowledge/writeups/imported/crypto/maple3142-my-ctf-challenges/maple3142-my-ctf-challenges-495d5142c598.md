# pettan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D39BC545773D3486`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/pettan/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/pettan/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

題目給了個 RSA 的加密 oracle ($e = 11$)，可以自己選擇是要加密 flag 還是自己選擇的數。加密時會額外加上另一個隨機產生的 padding，而生成 padding 的函數如下:

## Concept

題目給了個 RSA 的加密 oracle ($e = 11$)，可以自己選擇是要加密 flag 還是自己選擇的數。加密時會額外加上另一個隨機產生的 padding，而生成 padding 的函數如下:

## Objective

Reproduce the documented solution for pettan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 取得 padding

## Tools

python, sage

## Phases

### analysis: 取得 padding

首先第一關在於怎麼取得 padding。應該不難發現 generate padding 的時候是拿同樣的 64 bits 結合 bit shifting 弄出來的 1024 bits 數字。在 16 進位下也能發現它是一個重複的 pattern 反覆出現，所以當原本的 64 bits padding 為 $x$ 時，完整的 padding 可以表示為 $kx$，其中 $k$ 是一個常數。 所以輸入 $m=0$ 的就能得到 $c \equiv (kx)^e \pmod{n}$。接下來將 $k$ 乘到另一側變成 $x^e \equiv k^{-e}c \pmod{n}$。 因為 $64 \times 11 < 1024$，代表整數下的 $x^e$ 是小於 $n$ 的，所以直接將 $k^{-e}c$ 開十一次方根就能得到 $x$。 再來是因為 $x$ 是 64 bits 的數字，代表它其實是由 MT19937 的兩個輸出構成的。這邊可以選擇直接讀 CPython 的 source code 看它是怎麼做的，或是直接用下面的 Python 測試一下它的輸出規則: 可以知道它是類似 Little

```python
random.seed(8763); hex(random.getrandbits(64))
random.seed(8763); hex(random.getrandbits(32)), hex(random.getrandbits(32))
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/pettan/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/pettan/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
