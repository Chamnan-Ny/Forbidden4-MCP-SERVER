---
id: challenge-task-16-quantgnome-leap-8bf156
name: TASK 16 - Quantgnome Leap (fa3d00)
description: Charlie in the hotel has quantum gnome mysteries waiting to be solved. What is the flag that you find?
category: crypto
triggers: [task 16 - quantgnome leap, rsa, sans holiday hack challenge 2025, task, quantgnome, leap]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-417925a7d10e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 16 - Quantgnome Leap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-417925a7d10e.json` (`TECH-472C874DDBD35085`)
**Source validation:** `imported`

## When to use

- TASK 16 - Quantgnome Leap
- rsa
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

As soon as we access the terminal we are greeted with an ASCII-art animation of a gnome in a box who appears to disappear as soon as the box is opened - given the title of the task, it's quite clearly a reference to Schroedinger's famous cat that is locked in a box and is simultaneously dead and alive until the box is opened and its state is observed. The welcome text tells us that there is a _PQC key generation porgram_ on the system and that we should find and run it. There is a single folder

```bash
qgnome@quantgnome_leap:~$ cat .ssh/id_rsa.pub
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCya6rjv+pf55l/EvEIZW+yhBdrpBrS0rmyysVhdR5Zn2aatLVDhRnNQrH+si6SOaDAOPhOhy037auUveLhEFaQBDQIDqisQ8JoTT/TKhyO97h1IUkl3zmsuw4Kcu1r24L2UJCIVStiJR8vQU8U0Kg5eWuDRev9j+2VMGqF2hmYqssTNbxHNeNbEr1R6/wciSAa3hNwksqE3dYjbr07veKAIcWcsaPMRHmjHrHXdLLwyweXhgzidd3AgzDskub9XdAiXs2B93mFNbQWel+nE2smxUVUY+SLsGXDTXAJu5AqYXrDEJtSuCOCHKXyPX7WCbmAllQo1FB/9K59pI552+K062SvGDCeLEPpcELozU52/awX2yeldNOj7Bn/xXdKpSPHLUrhsj8y/9gVTnS/0q6VLzO8qIwzxdGh7P0OtQqMrSRkTLEHtdOjojTmT70WUpUaVWXf65X8ymY72G49lJjFVAyM6AFBQK/K52f0UTl4XnvkSHwxYNFyk7wGkE07pWU= gnome1
```

**Expected:** we see that the .

### 2. PROCEDURE : (command 2)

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

### 3. PROCEDURE : (command 3)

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

## Placeholders to review

`ED25519`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
