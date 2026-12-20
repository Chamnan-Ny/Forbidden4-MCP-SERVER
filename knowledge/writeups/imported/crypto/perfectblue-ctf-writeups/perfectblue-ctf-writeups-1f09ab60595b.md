# another secret note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-944F2ACCAF4AED27`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/HITCON/another-secret-note/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/HITCON/another-secret-note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

Used method 1. in here to get user_secret. The original message would be like: So, we set IV to enc('{"secret": "hitc') and then set ciphertext to: By xoring random byte to each byte of wedonknow, we can recover user_secret. The solver is solver_first.py, and user_flag is <REDACTED_FLAG>

## Concept

Used method 1. in here to get user_secret. The original message would be like: So, we set IV to enc('{"secret": "hitc') and then set ciphertext to: By xoring random byte to each byte of wedonknow, we can recover user_secret. The solver is solver_first.py, and user_flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for another secret note and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting user secret
- Getting user secret (command 2)
- Getting encrypted admin messages

## Phases

### analysis: Getting user secret

Used method 1. in here to get user_secret. The original message would be like: So, we set IV to enc('{"secret": "hitc') and then set ciphertext to: By xoring random byte to each byte of wedonknow, we can recover user_secret. The solver is solver_first.py, and user_flag is <REDACTED_FLAG>

Documented artifact:
0123456789012345
{"secret": "hitc
on{wedonknow", "
who": "user", "n
ame": "test"}

### analysis: Getting user secret (command 2)

Used method 1. in here to get user_secret. The original message would be like: So, we set IV to enc('{"secret": "hitc') and then set ciphertext to: By xoring random byte to each byte of wedonknow, we can recover user_secret. The solver is solver_first.py, and user_flag is <REDACTED_FLAG>

Documented artifact:
0123456789012345
{"{wedonknow ,  
who": "user", "n
ame": "test"}

### analysis: Getting encrypted admin messages

Used method 2. to get any message we want. Check solver_second.py. From this point, we used two messages to get admin_secret:

**Expected:** {"cmd": "get_secret", "who": "admin", "name": "admin", "a": "a", "secret": "012345678901234}"}
eyJjaXBoZXIiOiAiZTM3ODVmYTM3MTU2YzM3NjI2Y2UwM2Y3NDk4Y2ZkMDBiYWQzYTczZDY2OGI2NDFhNDk1YWNmMzdmYzk1ZThjYzJmZTJiM2I3ODEyY2JkYzJmZGJmYjVkMmM3OTkwOTJmOTcyYmI1YmM4MGNjZmFiOGZhZjg2Y2Q4NWE4MzA1MjE4Yjk0Y2M4ZmQ0YWQyN2Q5ZTdjMGZjMGYxYTk0ZWE2Y2Q1OTc3NWU5NDY5MzM1M2YzZDNiZThlNzM0MTI2NWZmIn0=

{"cmd": "get_secret", "who": "admin", "name": "admin", "a": "aaaaaa", "secret": "012345678901234}"}
eyJjaXBoZXIiOiAiOGQ1YzFmNmE3ODliODJiM2I2NTBlZjJiYjAxNDE5YjQzN2UwMzM1NmQxNTljMGZiMjVlMGQxZTRiYWM4ZGUyNjA1NWVhZjEzODg4NjJmMGMzZDUxYmQ3NDZlNWZhOTVkYTZmNmVjYzkxZmU3NzZiMDc2M2YzZjgwNmQ0NDRlMDU0NzEyOGM4ZjZkZjc5MzRhMzUwNjM0NjM5MjE5NDkyY2I3YmMzMzcxYTc5NDk2YmIwZjQyZmZkMDM2MmE2MjNhYWYxZGY2ZWFhNmYyMDU2Zjk0ODkwNDA2M2I5NTRlNGEifQ==

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/HITCON/another-secret-note/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/HITCON/another-secret-note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
