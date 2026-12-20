# Guess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77EED220F9C8AAF6`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: mis/guess/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/mis/guess/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

秘密の数列を正しい順序で予測することができればフラグを取得できます。 秘密の数列に対して、指定したインデックスに対応する新たな数列を取得できますが、14回までしかクエリが送れない上に、出力はシャッフルされてしまいます。 簡単のためN=8の場合を考えてみます。 まずはインデックスの特定の位のビットが立っている数列を取得します。 ある整数$n$に注目した際に、実は$n$を2進法表記したときのビット列と$n$が数列に含まれているか否かが対応します。例えば、0は0thと2ndの数列に含まれているので、もとの数列の$(101)_2=5$番目に対応することがわかります。 問題ではN=10000ですが、$\log_2(10000) = 13.287.. < 14$ですから、14回のクエリで数列全体を復元することができます。 If you can predict the secret sequence in the correct order, you can obtain the flag. You can obtain a new sequence corresponding to the specified index for the secret sequence, but you can only send up to 14 queries, and the output will be shuffled. Let's consider the case of N=8 for simplicity. First, we obtain the sequences where the b

## Concept

秘密の数列を正しい順序で予測することができればフラグを取得できます。 秘密の数列に対して、指定したインデックスに対応する新たな数列を取得できますが、14回までしかクエリが送れない上に、出力はシャッフルされてしまいます。 簡単のためN=8の場合を考えてみます。 まずはインデックスの特定の位のビットが立っている数列を取得します。 ある整数$n$に注目した際に、実は$n$を2進法表記したときのビット列と$n$が数列に含まれているか否かが対応します。例えば、0は0thと2ndの数列に含まれているので、もとの数列の$(101)_2=5$番目に対応することがわかります。 問題ではN=10000ですが、$\log_2(10000) = 13.287.. < 14$ですから、14回のクエリで数列全体を復元することができます。 If you can predict the secret sequence in the correct order, you can obtain the flag. You can obtain a new sequence corresponding to the specified index for the secret sequence, but you can only send up to 14 queries, and the output will be shuffled. Let's consider the case of N=8 for simplicity. First, we obtain the sequences where the b

## Objective

Reproduce the documented solution for Guess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 問題文
- 解法
- 解法 (command 2)

## Tools

netcat

## Phases

### analysis: 問題文

Guess the numbers 🤔

```bash
nc guess-mis.wanictf.org 50018
```

### analysis: 解法

秘密の数列を正しい順序で予測することができればフラグを取得できます。 秘密の数列に対して、指定したインデックスに対応する新たな数列を取得できますが、14回までしかクエリが送れない上に、出力はシャッフルされてしまいます。 簡単のためN=8の場合を考えてみます。 まずはインデックスの特定の位のビットが立っている数列を取得します。 ある整数$n$に注目した際に、実は$n$を2進法表記したときのビット列と$n$が数列に含まれているか否かが対応します。例えば、0は0thと2ndの数列に含まれているので、もとの数列の$(101)_2=5$番目に対応することがわかります。 問題ではN=10000ですが、$\log_2(10000) = 13.287..  [0, 5, 3, 4]
1st    [   |   | 2 | 3 |   |   | 6 | 5 ] -> [5, 2, 3, 6]
2nd    [   |   |   |   | 7 | 0 | 6 | 5 ] -> [7, 6, 0, 5]

**Expected:** index  |000|001|010|011|100|101|110|111|
value  [ 1 | 4 | 2 | 3 | 7 | 0 | 6 | 5 ]
...
index  |000|001|010|011|100|101|110|111|
value  [ 1 | 4 | 2 | 3 | 7 | 0 | 6 | 5 ]

### analysis: 解法 (command 2)

秘密の数列を正しい順序で予測することができればフラグを取得できます。 秘密の数列に対して、指定したインデックスに対応する新たな数列を取得できますが、14回までしかクエリが送れない上に、出力はシャッフルされてしまいます。 簡単のためN=8の場合を考えてみます。 まずはインデックスの特定の位のビットが立っている数列を取得します。 ある整数$n$に注目した際に、実は$n$を2進法表記したときのビット列と$n$が数列に含まれているか否かが対応します。例えば、0は0thと2ndの数列に含まれているので、もとの数列の$(101)_2=5$番目に対応することがわかります。 問題ではN=10000ですが、$\log_2(10000) = 13.287..  [0, 5, 3, 4]
1st    [   |   | 2 | 3 |   |   | 6 | 5 ] -> [5, 2, 3, 6]
2nd    [   |   |   |   | 7 | 0 | 6 | 5 ] -> [7, 6, 0, 5]

**Expected:** index  |000|001|010|011|100|101|110|111|
value  [ 1 | 4 | 2 | 3 | 7 | 0 | 6 | 5 ]
...
index  |000|001|010|011|100|101|110|111|
value  [ 1 | 4 | 2 | 3 | 7 | 0 | 6 | 5 ]

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `mis/guess/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/mis/guess/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
