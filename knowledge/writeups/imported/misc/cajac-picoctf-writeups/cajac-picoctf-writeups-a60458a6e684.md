# binhexa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77F9BBAB5E58FE59`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/General_Skills/binhexa.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/binhexa.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/404

## Concept

Challenge link: https://learn.cylabacademy.org/library/404

## Objective

Reproduce the documented solution for binhexa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Connect to the site
- Manual solution
- Python solution

## Tools

netcat, python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/404

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2024, General Skills, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: NANA AMA ATOMBO-SACKEY

Description:
How well can you perfom basic binary operations?

Start searching for the flag here nc titan.picoctf.net 62850

Hints:
(None)

### analysis: Connect to the site

We connect to the site with netcat We are expected to solve six logical computations of binary numbers.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ nc titan.picoctf.net 62850

Welcome to the Binary Challenge!"
Your task is to perform the unique operations in the given order and find the final result in hexadecimal that yields the flag.

Binary Number 1: 10110101
Binary Number 2: 11011111

Question 1/6:
Operation 1: '<<'
Perform a left shift of Binary Number 1 by 1 bits.
Enter the binary result:
```

### exploitation: Manual solution

This could be done manually (which is good for your understanding but tedious) If you aren't familiar with the operations they are:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ nc titan.picoctf.net 62850

Welcome to the Binary Challenge!"
Your task is to perform the unique operations in the given order and find the final result in hexadecimal that yields the flag.

Binary Number 1: 10110101
Binary Number 2: 11011111

Question 1/6:
Operation 1: '>'
Perform a right shift of Binary Number 2 by 1 bits .
Enter the binary result: 1101111
Correct!

Question 3/6:
Operation 3: '|'
Perform the operation on Binary Number 1&2.
Enter the binary result: 11111111
Correct!

Question 4/6:
Operation 4: '&'
Perform the operation on Binary Number 1&2.
Enter the binary result: 10010101
Correct!

Question 5/6:
Operation 5: '*'
Perform the operation on Binary Number 1&2.
Enter the binary result: 1001110110101011
Correct!

Question 6/6:
Operation 6: '+'
Perform the operation on Binary Number 1&2.
Enter the binary result: 110010100
Correct!

Enter the results of the last operation in hexadecimal: 194

Correct answer!
The flag is: <REDACTED_FLAG>
```

**Expected:** > (Logical right shift)
| (OR)
& (AND)
* (Multiplication)
+ (Addition)

### exploitation: Python solution

Alternatively, we could use Python) to solve one or more problems for us like this For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(bin(a > 1)[2:])"
1101111

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(bin(a | b)[2:])"
11111111

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(bin(a & b)[2:])"
10010101

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(bin(a * b)[2:])"
1001110110101011

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(bin(a + b)[2:])"
110010100

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/General_Skills/binhexa]
└─$ python -c "a=0b10110101; b=0b11011111; print(hex(a + b)[2:])"
194
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/General_Skills/binhexa.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/General_Skills/binhexa.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
