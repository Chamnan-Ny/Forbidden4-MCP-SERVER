# CONFidence DS CTF Teaser: Crypto100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD73B86C2044F7C8`
> Repository: ctfs/write-ups-2014
> Original path: confidence-ds-ctf-teaser/crypto100/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/confidence-ds-ctf-teaser/crypto100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Confidence Ds CTF Teaser
**Difficulty:** 

## Description

The lottery is a Python script that uses pycrypto, so run easy_install pycrypto if you want to run it locally. Let’s connect to the online service and see how it works: Cross-referencing this with the source code, it becomes clear there these are the three options for each round: 1. Bet $5. If you guess the number from 0 to 1000 correctly, you win $100 (i.e. a profit of $95). 2. Withdraw your money. This displays the flag if you have $1337 or more, and fails otherwise. Either way it also reveals the lucky number that you were supposed to guess. 3. Quit the game. Looking more closely, we learn that the lottery uses the same AES encryption key for each round in the same connection/session: How

## Concept

The lottery is a Python script that uses pycrypto, so run easy_install pycrypto if you want to run it locally. Let’s connect to the online service and see how it works: Cross-referencing this with the source code, it becomes clear there these are the three options for each round: 1. Bet $5. If you guess the number from 0 to 1000 correctly, you win $100 (i.e. a profit of $95). 2. Withdraw your money. This displays the flag if you have $1337 or more, and fails otherwise. Either way it also reveals the lucky number that you were supposed to guess. 3. Quit the game. Looking more closely, we learn that the lottery uses the same AES encryption key for each round in the same connection/session: How

## Objective

Reproduce the documented solution for CONFidence DS CTF Teaser: Crypto100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python

## Phases

### analysis: Write-up

The lottery is a Python script that uses pycrypto, so run easy_install pycrypto if you want to run it locally. Let’s connect to the online service and see how it works: Cross-referencing this with the source code, it becomes clear there these are the three options for each round: 1. Bet $5. If you guess the number from 0 to 1000 correctly, you win $100 (i.e. a profit of $95). 2. Withdraw your money. This displays the flag if you have $1337 or more, and fails otherwise. Either way it also reveals

```bash
nc {target_ip} 10001
###############################################################################
#                                                                             #
# Welcome to our Lotto!                                                       #
# Bid for $5, win $100!                                                       #
# Our system is provably fair:                                                #
#    Before each bid you'll receive encrypted result                          #
#    After the whole game we will reveal the key to you                       #
#    Then, you can decrypt results and verify that we haven't cheated on you! #
#     (e.g. by drawing based on your input)                                   #
#                                                                             #
###############################################################################

Your money: $100
Round verification: 18167373f0918114f833cdbc184202bf

Your choice:
        1. Buy a coupon for $5
        2. Withdraw your money
        3. Quit
1
Your guess (0-1000): 42
You lost!
The lucky number was: 182
[enter] to continue...

Your money: $95
Round verification: 30b15b44ce3cbfb2b936538c36e41bc5

Your choice:
        1. Buy a coupon for $5
        2. Withdraw your money
        3. Quit
2
You cannot withdraw your money until you get $1337!
The lucky number was: 292
[enter] to continue...

Your money: $95
Round verification: 1e3f942dfd3f5718789e14ebf570eae7

Your choice:
        1. Buy a coupon for $5
        2. Withdraw your money
        3. Quit
3
The lucky number was: 342
Verification key: 5e230c5a1f2b766309ec28bf2eff01d8
```

**Expected:** reveals the lucky number that you were supposed to guess.

**Fallback:** if you have $1337 or more, and fails otherwise.

### analysis: Write-up (command 2)

The lottery is a Python script that uses pycrypto, so run easy_install pycrypto if you want to run it locally. Let’s connect to the online service and see how it works: Cross-referencing this with the source code, it becomes clear there these are the three options for each round: 1. Bet $5. If you guess the number from 0 to 1000 correctly, you win $100 (i.e. a profit of $95). 2. Withdraw your money. This displays the flag if you have $1337 or more, and fails otherwise. Either way it also reveals

```py
key = Random.new().read(16) # slow, but secure
aes = AES.new(key, AES.MODE_ECB)
```

**Expected:** reveals the lucky number that you were supposed to guess.

**Fallback:** if you have $1337 or more, and fails otherwise.

### analysis: Write-up (command 3)

The lottery is a Python script that uses pycrypto, so run easy_install pycrypto if you want to run it locally. Let’s connect to the online service and see how it works: Cross-referencing this with the source code, it becomes clear there these are the three options for each round: 1. Bet $5. If you guess the number from 0 to 1000 correctly, you win $100 (i.e. a profit of $95). 2. Withdraw your money. This displays the flag if you have $1337 or more, and fails otherwise. Either way it also reveals

Documented artifact:
salted = str(luckyNumber) + '#'
salted = randomExtend(salted)

**Expected:** reveals the lucky number that you were supposed to guess.

**Fallback:** if you have $1337 or more, and fails otherwise.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `confidence-ds-ctf-teaser/crypto100/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/confidence-ds-ctf-teaser/crypto100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
