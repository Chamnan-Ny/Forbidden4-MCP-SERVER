# TASK 16 - Quantgnome Leap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-472C874DDBD35085`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 2/ACT2 - TASK16 - Quantgnome Leap.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%202/ACT2%20-%20TASK16%20-%20Quantgnome%20Leap.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Charlie in the hotel has quantum gnome mysteries waiting to be solved. What is the flag that you find?

## Concept

Charlie in the hotel has quantum gnome mysteries waiting to be solved. What is the flag that you find?

## Objective

Charlie in the hotel has quantum gnome mysteries waiting to be solved. What is the flag that you find?

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

file

## Phases

### analysis: PROCEDURE :

As soon as we access the terminal we are greeted with an ASCII-art animation of a gnome in a box who appears to disappear as soon as the box is opened - given the title of the task, it's quite clearly a reference to Schroedinger's famous cat that is locked in a box and is simultaneously dead and alive until the box is opened and its state is observed. The welcome text tells us that there is a _PQC key generation porgram_ on the system and that we should find and run it. There is a single folder

```bash
qgnome@quantgnome_leap:~$ cat .ssh/id_rsa.pub
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCya6rjv+pf55l/EvEIZW+yhBdrpBrS0rmyysVhdR5Zn2aatLVDhRnNQrH+si6SOaDAOPhOhy037auUveLhEFaQBDQIDqisQ8JoTT/TKhyO97h1IUkl3zmsuw4Kcu1r24L2UJCIVStiJR8vQU8U0Kg5eWuDRev9j+2VMGqF2hmYqssTNbxHNeNbEr1R6/wciSAa3hNwksqE3dYjbr07veKAIcWcsaPMRHmjHrHXdLLwyweXhgzidd3AgzDskub9XdAiXs2B93mFNbQWel+nE2smxUVUY+SLsGXDTXAJu5AqYXrDEJtSuCOCHKXyPX7WCbmAllQo1FB/9K59pI552+K062SvGDCeLEPpcELozU52/awX2yeldNOj7Bn/xXdKpSPHLUrhsj8y/9gVTnS/0q6VLzO8qIwzxdGh7P0OtQqMrSRkTLEHtdOjojTmT70WUpUaVWXf65X8ymY72G49lJjFVAyM6AFBQK/K52f0UTl4XnvkSHwxYNFyk7wGkE07pWU= gnome1
```

**Expected:** we see that the .

### analysis: PROCEDURE : (command 2)

As soon as we access the terminal we are greeted with an ASCII-art animation of a gnome in a box who appears to disappear as soon as the box is opened - given the title of the task, it's quite clearly a reference to Schroedinger's famous cat that is locked in a box and is simultaneously dead and alive until the box is opened and its state is observed. The welcome text tells us that there is a _PQC key generation porgram_ on the system and that we should find and run it. There is a single folder

```bash
qgnome@quantgnome_leap:~$ ssh -i .ssh/id_rsa gnome1@localhost
###########################################################################################################################################################################################

Welcome, gnome1 user! You made the first leap!

You authenticated with an RSA key, but that isn't very secure in a post-quantum world. RSA depends on large prime numbers, which a quantum computer can easily solve with something like
Shor's algorithm.

Take a look around and see if you can find a way to login to the gnome2 account.

###########################################################################################################################################################################################
```

**Expected:** we see that the .

### analysis: PROCEDURE : (command 3)

As soon as we access the terminal we are greeted with an ASCII-art animation of a gnome in a box who appears to disappear as soon as the box is opened - given the title of the task, it's quite clearly a reference to Schroedinger's famous cat that is locked in a box and is simultaneously dead and alive until the box is opened and its state is observed. The welcome text tells us that there is a _PQC key generation porgram_ on the system and that we should find and run it. There is a single folder

```bash
gnome1@pqc-server:~$ ssh -i .ssh/id_ed25519 gnome2@localhost
###########################################################################################################################################################################################

Welcome, gnome2 user! You made the second leap!

You authenticated with an ED25519 key, smaller than an RSA key, but still not secure in a post-quantum world due to Shor's algorithm.

Take a look around and see if you can find a way to login to the gnome3 account.

###########################################################################################################################################################################################
```

**Expected:** we see that the .

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 2/ACT2 - TASK16 - Quantgnome Leap.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%202/ACT2%20-%20TASK16%20-%20Quantgnome%20Leap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
