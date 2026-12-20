# Revenge of Baby Shock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7144DA1519E1A842`
> Repository: FrenchRoomba/ctf-writeup-HITCON-CTF-2020
> Original path: revenge-of-baby-shock/README.md
> Source: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/revenge-of-baby-shock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

To begin, we connect and see what we have: As we weren't sure what characters were best to use at this point, we wrote a pwntools script that would verify what printable ascii characters can be sent to the server without causing an error. This is relatively simple as the check is performed before the command runs, so we can test it by checking if we get an error when running a command like id # ;. If we get an error, the character (; in this case) wasn't allowed. The full list of characters allowed isn't particularly interesting, but we did notice that parenthesis, both ( and ) were allowed. This lets us re-define an allowed command as a function, which lets us execute an arbitrary command.

## Concept

To begin, we connect and see what we have: As we weren't sure what characters were best to use at this point, we wrote a pwntools script that would verify what printable ascii characters can be sent to the server without causing an error. This is relatively simple as the check is performed before the command runs, so we can test it by checking if we get an error when running a command like id # ;. If we get an error, the character (; in this case) wasn't allowed. The full list of characters allowed isn't particularly interesting, but we did notice that parenthesis, both ( and ) were allowed. This lets us re-define an allowed command as a function, which lets us execute an arbitrary command.

## Objective

Reproduce the documented solution for Revenge of Baby Shock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

netcat, pwntools

## Phases

### exploitation: Solution

To begin, we connect and see what we have: As we weren't sure what characters were best to use at this point, we wrote a pwntools script that would verify what printable ascii characters can be sent to the server without causing an error. This is relatively simple as the check is performed before the command runs, so we can test it by checking if we get an error when running a command like id # ;. If we get an error, the character (; in this case) wasn't allowed. The full list of characters allo

```bash
connected!
welcome to Baby shock's revenge !!!
help
Available Commands:
pwd ls mkdir netstat sort printf exit help id mount df du find history touch
```

### exploitation: Solution (command 2)

To begin, we connect and see what we have: As we weren't sure what characters were best to use at this point, we wrote a pwntools script that would verify what printable ascii characters can be sent to the server without causing an error. This is relatively simple as the check is performed before the command runs, so we can test it by checking if we get an error when running a command like id # ;. If we get an error, the character (; in this case) wasn't allowed. The full list of characters allo

```bash
id () vim
id
```

## Source

- Repository: `FrenchRoomba/ctf-writeup-HITCON-CTF-2020`
- Path: `revenge-of-baby-shock/README.md`
- Commit: `0cfe3b00bd27a0fdef49e9bd233914674475bf3c`
- URL: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/revenge-of-baby-shock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
