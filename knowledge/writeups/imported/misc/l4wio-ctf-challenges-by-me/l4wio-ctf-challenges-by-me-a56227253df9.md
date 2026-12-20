# Tower 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F5C80AD93639691`
> Repository: l4wio/CTF-challenges-by-me
> Original path: svattt-2016/final/challenges/Daemons/tower4/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/svattt-2016/final/challenges/Daemons/tower4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Svattt 2016
**Difficulty:** 

## Description

There is no SQLi here. Take a a look at: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2016/final/challenges/Daemons/tower4/tower4.py#L223-L229 You can see that, it's trying to .format twice 1st time: What if we let username as {e2}, and let email be admin We can bypass the check if there is any of existence username already. By setup like this, I turned this into sort of format/template injection.

## Concept

There is no SQLi here. Take a a look at: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2016/final/challenges/Daemons/tower4/tower4.py#L223-L229 You can see that, it's trying to .format twice 1st time: What if we let username as {e2}, and let email be admin We can bypass the check if there is any of existence username already. By setup like this, I turned this into sort of format/template injection.

## Objective

Reproduce the documented solution for Tower 4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bug
- Bug (command 2)

## Phases

### analysis: Bug

There is no SQLi here. Take a a look at: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2016/final/challenges/Daemons/tower4/tower4.py#L223-L229 You can see that, it's trying to .format twice 1st time: What if we let username as {e2}, and let email be admin We can bypass the check if there is any of existence username already. By setup like this, I turned this into sort of format/template injection.

Documented artifact:
INSERT INTO users VALUES ('{u1}','{qa1}','{p1}','{e1}'),

**Expected:** INSERT INTO users VALUES ('abcdef','aaa','...random password...','abc@def.com'),
...
INSERT INTO users VALUES ('abcdef','aaa','...random password...','abc@def.com'),('abcdef','aaa','...random password 2...','abc@def.com')

### analysis: Bug (command 2)

There is no SQLi here. Take a a look at: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2016/final/challenges/Daemons/tower4/tower4.py#L223-L229 You can see that, it's trying to .format twice 1st time: What if we let username as {e2}, and let email be admin We can bypass the check if there is any of existence username already. By setup like this, I turned this into sort of format/template injection.

Documented artifact:
INSERT INTO users VALUES ('abcdef','aaa','...random password...','abc@def.com'),('{u2}','{qa2}','{p2}','{e2}')

**Expected:** INSERT INTO users VALUES ('abcdef','aaa','...random password...','abc@def.com'),
...
INSERT INTO users VALUES ('abcdef','aaa','...random password...','abc@def.com'),('abcdef','aaa','...random password 2...','abc@def.com')

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `svattt-2016/final/challenges/Daemons/tower4/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/svattt-2016/final/challenges/Daemons/tower4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
