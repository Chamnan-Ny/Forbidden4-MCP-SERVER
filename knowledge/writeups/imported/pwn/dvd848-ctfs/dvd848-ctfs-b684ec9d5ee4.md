# The Vault 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DF19BEF3438DCBC`
> Repository: Dvd848/CTFs
> Original path: 2021_Matrix/The_Vault_2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/The_Vault_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2021 Matrix
**Difficulty:** 

## Description

This is the follow-up challenge for The Vault 1. Let's connect to the attached service: Using this UI, we can encrypt letters: We can see that encrypting the same letter a few times results in different outputs (and a different base). Also, it looks like the program accepts only uppercase letters: To try and reverse engineer the encryption scheme let's try to concentrate on the cases where a specific letter gets encrypted to a the same output. For example, let's examine the cases where A gets encrypted to G: Here we extract the bases for the cases where A was encrypted to G out of 100 attempts. Now, the most trivial way to arrive from such large values to something in the neighborhood is to

## Concept

This is the follow-up challenge for The Vault 1. Let's connect to the attached service: Using this UI, we can encrypt letters: We can see that encrypting the same letter a few times results in different outputs (and a different base). Also, it looks like the program accepts only uppercase letters: To try and reverse engineer the encryption scheme let's try to concentrate on the cases where a specific letter gets encrypted to a the same output. For example, let's examine the cases where A gets encrypted to G: Here we extract the bases for the cases where A was encrypted to G out of 100 attempts. Now, the most trivial way to arrive from such large values to something in the neighborhood is to

## Objective

Reproduce the documented solution for The Vault 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

This is the follow-up challenge for The Vault 1. Let's connect to the attached service: Using this UI, we can encrypt letters: We can see that encrypting the same letter a few times results in different outputs (and a different base). Also, it looks like the program accepts only uppercase letters: To try and reverse engineer the encryption scheme let's try to concentrate on the cases where a specific letter gets encrypted to a the same output. For example, let's examine the cases where A gets en

```bash
root@kali:~# nc challenges.ctfd.io 30441
 _____  _              __     __               _  _              ____
|_   _|| |__    ___    \ \   / /  __ _  _   _ | || |_           |___ \
  | |  | '_ \  / _ \    \ \ / /  / _` || | | || || __|  _____     __) |
  | |  | | | ||  __/     \ V /  | (_| || |_| || || |_  |_____|   / __/
  |_|  |_| |_| \___|      \_/    \__,_| \__,_||_| \__|          |_____|

 ____  ____  ____  ____  ____  ____  ____
||A ||||B ||||C ||||D ||||E ||||F ||||G ||
||__||||__||||__||||__||||__||||__||||__||
|/__\||/__\||/__\||/__\||/__\||/__\||/__\|
 ____  ____  ____  ____  ____  ____  ____
||H ||||I ||||J ||||K ||||L ||||M ||||N ||
||__||||__||||__||||__||||__||||__||||__||
|/__\||/__\||/__\||/__\||/__\||/__\||/__\|
 ____  ____  ____  ____  ____  ____  ____
||O ||||P ||||Q ||||R ||||S ||||T ||||U ||
||__||||__||||__||||__||||__||||__||||__||
|/__\||/__\||/__\||/__\||/__\||/__\||/__\|
 ____  ____  ____  ____  ____  ____  ____
||* ||||V ||||W ||||X ||||Y ||||Z ||||# ||
||__||||__||||__||||__||||__||||__||||__||
|/__\||/__\||/__\||/__\||/__\||/__\||/__\|

Welcome Agent, we need your help to open a Secure Vault.
This time, More Twisted Vault !!!
We managed to intercept some of the encryption method of the vault.
Be aware, You have one time chance to submit the password
Good luck !!!

*************** Main Menu ***************
*                                       *
*  [ 1 ] ---- Encrypt a Letter          *
*  [ 2 ] ---- Print Encrypted Password  *
*  [ 3 ] ---- Submit Password           *
*  [-1 ] ---- Quit                      *
*                                       *
*****************************************
```

**Expected:** root@kali:/media/sf_CTFs/matrix/The_Vault_2# python3 solve.py
[+] Opening connection to challenges.ctfd.io on port 30441: Done
[*] Received samples for 624 random numbers
[*] Encrypted password: <REDACTED_SECRET>'
[*] Decrypted password: <REDACTED_SECRET>'
[+] Receiving all data: Done (59B)
[*] Closed connection to challenges.ctfd.io port 30441
Congrats !!!
<REDACTED_FLAG>

### exploitation: Solution (command 2)

This is the follow-up challenge for The Vault 1. Let's connect to the attached service: Using this UI, we can encrypt letters: We can see that encrypting the same letter a few times results in different outputs (and a different base). Also, it looks like the program accepts only uppercase letters: To try and reverse engineer the encryption scheme let's try to concentrate on the cases where a specific letter gets encrypted to a the same output. For example, let's examine the cases where A gets en

```bash
Enter input:
1
Please enter a letter to encrypt
A
Your encrypted letter is: K
Based on: 2317227390

Enter input:
1
Please enter a letter to encrypt
A
Your encrypted letter is: N
Based on: 712378095

Enter input:
1
Please enter a letter to encrypt
A
Your encrypted letter is: V
Based on: 2480001805

Enter input:
1
Please enter a letter to encrypt
B
Your encrypted letter is: S
Based on: 459486525

Enter input:
1
Please enter a letter to encrypt
B
Your encrypted letter is: C
Based on: 4235487127
```

**Expected:** root@kali:/media/sf_CTFs/matrix/The_Vault_2# python3 solve.py
[+] Opening connection to challenges.ctfd.io on port 30441: Done
[*] Received samples for 624 random numbers
[*] Encrypted password: <REDACTED_SECRET>'
[*] Decrypted password: <REDACTED_SECRET>'
[+] Receiving all data: Done (59B)
[*] Closed connection to challenges.ctfd.io port 30441
Congrats !!!
<REDACTED_FLAG>

### exploitation: Solution (command 3)

This is the follow-up challenge for The Vault 1. Let's connect to the attached service: Using this UI, we can encrypt letters: We can see that encrypting the same letter a few times results in different outputs (and a different base). Also, it looks like the program accepts only uppercase letters: To try and reverse engineer the encryption scheme let's try to concentrate on the cases where a specific letter gets encrypted to a the same output. For example, let's examine the cases where A gets en

```bash
*************** Main Menu ***************
*                                       *
*  [ 1 ] ---- Encrypt a Letter          *
*  [ 2 ] ---- Print Encrypted Password  *
*  [ 3 ] ---- Submit Password           *
*  [-1 ] ---- Quit                      *
*                                       *
*****************************************

Enter input:
1
Please enter a letter to encrypt
a
You can only encrpyt one uppercase letter
```

**Expected:** root@kali:/media/sf_CTFs/matrix/The_Vault_2# python3 solve.py
[+] Opening connection to challenges.ctfd.io on port 30441: Done
[*] Received samples for 624 random numbers
[*] Encrypted password: <REDACTED_SECRET>'
[*] Decrypted password: <REDACTED_SECRET>'
[+] Receiving all data: Done (59B)
[*] Closed connection to challenges.ctfd.io port 30441
Congrats !!!
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Matrix/The_Vault_2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/The_Vault_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
