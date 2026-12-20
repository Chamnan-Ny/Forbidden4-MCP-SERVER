# Cyber Security Challenge 2015: Lottery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06272156A684501E`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/network-security/lottery/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/network-security/lottery/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Network Security Points: 50 Description: Come and throw away your money at the NViso Lottery! {target_ip}:10004

## Concept

Category: Network Security Points: 50 Description: Come and throw away your money at the NViso Lottery! {target_ip}:10004

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Lottery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, pwntools

## Phases

### analysis: Write-up

Let's connect to the lottery service: Quick little solution:

Documented artifact:
root@kali:~# nc localhost 55567
################################################################################
Welcome to the NVISO lottery!
You start out with $100.
Each bet will cost you $10.
Guess the correct number, and you'll win $75!
Each number is chosen at random from the range [0, 1000].
If you feel you've been cheated, you can use the ticket ID to get feedback

Earn more than $1337 and get a special prize!
################################################################################

Want to play another round?
Current money: $100
1. Yes
2. No

1
Good luck! (id #KEkxCihJMTg4MDkKSTg0MDIKSTIwNjUzCnRwMQpOdC4=)
Please enter a number between 0 and 1000:
100
Too bad, the answer was 729

Want to play another round?
Current money: $90
1. Yes
2. No

2
Oh.. okay then. Bye!

### analysis: Write-up (command 2)

Let's connect to the lottery service: Quick little solution:

```python
>>> from base64 import b64decode
>>> b64decode("KEkxCihJMTg4MDkKSTg0MDIKSTIwNjUzCnRwMQpOdC4=")
'(I1\n(I18809\nI8402\nI20653\ntp1\nNt.'
>>>
```

### analysis: Write-up (command 3)

Let's connect to the lottery service: Quick little solution:

```python
>>> import pickle
>>> s = b64decode("KEkxCihJMTg4MDkKSTg0MDIKSTIwNjUzCnRwMQpOdC4=")
>>> pickle.loads(s)
(1, (18809, 8402, 20653), None)
>>>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/network-security/lottery/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/network-security/lottery/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
