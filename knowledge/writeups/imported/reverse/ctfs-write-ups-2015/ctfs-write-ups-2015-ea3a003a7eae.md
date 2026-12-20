# Cyber Security Challenge 2015: Reverse That Binary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-174591C2F5CE1A09`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/reverse-engineering/reverse-that-binary/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/reverse-engineering/reverse-that-binary/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 20 Description: We received a binary that guards a flag. However, the password has been lost. Can you still retrieve the flag? login

## Concept

Category: Reverse Engineering Points: 20 Description: We received a binary that guards a flag. However, the password has been lost. Can you still retrieve the flag? login

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: Reverse That Binary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings

## Phases

### analysis: Write-up

Let's run the binary:

Documented artifact:
root@jeroen-u64:/media/sf_SHARED/CSC# chmod +x login
root@jeroen-u64:/media/sf_SHARED/CSC# ./login
Please fill in the password:test
Please fill in the password:^C
root@jeroen-u64:/media/sf_SHARED/CSC#

### analysis: Write-up (command 2)

Let's run the binary:

Documented artifact:
root@jeroen-u64:/media/sf_SHARED/CSC# strings login

%"	 
impo
ssib
le_t
o_gu
ess_
pass
word
fffff.
l$ L
t$(L
|$0H
Please fill in the password:
<REDACTED_SECRET> password
Flag: You_hacked_it
;*3$"
zPLR
root@jeroen-u64:/media/sf_SHARED/CSC#

### analysis: Write-up (command 3)

Let's run the binary:

Documented artifact:
root@jeroen-u64:/media/sf_SHARED/CSC# ./login 
Please fill in the password:<REDACTED_SECRET>
Correct password
Flag: You_hacked_it
root@jeroen-u64:/media/sf_SHARED/CSC#

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/reverse-engineering/reverse-that-binary/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/reverse-engineering/reverse-that-binary/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
