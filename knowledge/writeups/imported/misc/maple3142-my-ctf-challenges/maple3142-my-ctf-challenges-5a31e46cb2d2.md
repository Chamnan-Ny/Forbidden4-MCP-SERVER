# JeetQode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F406C97A783D8BEA`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/JeetQode/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/JeetQode/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

JeetQode - The World's Leading Online JQ Programming Learning Platform You don't have to read the source code to solve this challenge. The source code is provided in case that the description isn't clear.

## Concept

JeetQode - The World's Leading Online JQ Programming Learning Platform You don't have to read the source code to solve this challenge. The source code is provided in case that the description isn't clear.

## Objective

Reproduce the documented solution for JeetQode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Is Palindrome
- Is Palindrome (command 2)
- Invert Binary Tree
- Invert Binary Tree (command 2)

## Tools

python

## Phases

### analysis: Is Palindrome

輸入是一個字串，輸出是 boolean 代表它是否是迴文而已。 解法就是直接比對 reverse 之後是否相同即可:

Documented artifact:
Input: "aba"
Output: true

Input: "peko"
Output: false

### analysis: Is Palindrome (command 2)

輸入是一個字串，輸出是 boolean 代表它是否是迴文而已。 解法就是直接比對 reverse 之後是否相同即可:

Documented artifact:
(.|split("")|reverse|join(""))==.

### analysis: Invert Binary Tree

輸入是個 json 的 binary tree，需要將 left 和 right 交換，左右的子樹也要分別 invert 過才行， 做法就是寫個 invert 函數讓它遞迴下去處理即可，和 tree traversal 一樣: type 和 .|type 是一樣的意思，單純判斷參數的類型而已

Documented artifact:
Input: {"left": 1, "right": 3}
Output: {"left": 3, "right": 1}

Input: {"left": 1, "right": {"left": 1, "right": 3}}
Output: {"left": {"left": 3, "right": 1}, "right": 1}

### analysis: Invert Binary Tree (command 2)

輸入是個 json 的 binary tree，需要將 left 和 right 交換，左右的子樹也要分別 invert 過才行， 做法就是寫個 invert 函數讓它遞迴下去處理即可，和 tree traversal 一樣: type 和 .|type 是一樣的意思，單純判斷參數的類型而已

Documented artifact:
def invert: if type=="number" then . else {left:.right|invert,right:.left|invert} end; .|invert

### analysis: AST Math

輸入是個精簡過的 Python AST，只包含 +-*/ 的四則運算而已，輸出就是四則運算出來的結果。 解法其實和前題幾乎一樣，只是要透過 value 判斷是否是數字，不是的話再判斷 op 去檢測 operator 然後做相對應的計算。一樣是用遞迴的方法寫 tree traversal 就很簡單:

Documented artifact:
Input: {"body": {"left": {"value": 1, "kind": null, "lineno": 1, "col_offset": 0, "end_lineno": 1, "end_col_offset": 1}, "op": "", "right": {"value": 2, "kind": null, "lineno": 1, "col_offset": 2, "end_lineno": 1, "end_col_offset": 3}, "lineno": 1, "col_offset": 0, "end_lineno": 1, "end_col_offset": 3}}
Output: 3

Input: {"body": {"left": {"left": {"value": 8, "kind": null, "lineno": 1, "col_offset": 1, "end_lineno": 1, "end_col_offset": 2}, "op": "", "right": {"value": 7, "kind": null, "lineno": 1, "col_offset": 3, "end_lineno": 1, "end_col_offset": 4}, "lineno": 1, "col_offset": 1, "end_lineno": 1, "end_col_offset": 4}, "op": "", "right": {"left": {"value": 6, "kind": null, "lineno": 1, "col_offset": 7, "end_lineno": 1, "end_col_offset": 8}, "op": "", "right": {"value": 3, "kind": null, "lineno": 1, "col_offset": 9, "end_lineno": 1, "end_col_offset": 10}, "lineno": 1, "col_offset": 7, "end_lineno": 1, "end_col_offset": 10}, "lineno": 1, "col_offset": 0, "end_lineno": 1, "end_col_offset": 11}}
Output: 38

### analysis: AST Math (command 2)

輸入是個精簡過的 Python AST，只包含 +-*/ 的四則運算而已，輸出就是四則運算出來的結果。 解法其實和前題幾乎一樣，只是要透過 value 判斷是否是數字，不是的話再判斷 op 去檢測 operator 然後做相對應的計算。一樣是用遞迴的方法寫 tree traversal 就很簡單:

Documented artifact:
def eval: if .|has("value") then .value elif .op|contains("Add") then (.left|eval)+(.right|eval) elif .op|contains("Sub") then (.left|eval)-(.right|eval) elif .op|contains("Mult") then (.left|eval)*(.right|eval) elif .op|contains("Div") then (.left|eval)/(.right|eval) else null end;.body|eval

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/JeetQode/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/JeetQode/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
