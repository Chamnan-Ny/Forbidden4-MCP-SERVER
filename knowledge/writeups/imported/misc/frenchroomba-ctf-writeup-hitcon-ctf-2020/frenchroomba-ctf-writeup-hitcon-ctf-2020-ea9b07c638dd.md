# Baby Shock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94DDD138C6826263`
> Repository: FrenchRoomba/ctf-writeup-HITCON-CTF-2020
> Original path: baby-shock/README.md
> Source: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/baby-shock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

When we connect to the server, we are running in a restricted shell, with very few commands available to us: We can tell that some characters have been blacklisted by using them with a comment, e.g.: From this we can determine that attacking the programs we are allowed to access directly is not likely to be fruitful, as all of those programs listed will require at least a - character to be exploited. Instead, attempting to attack the shell itself, it doesn't take long to see that a ; is allowed: This allows us to run commands outside of the restricted shell: Now we just need to find a program that will let us execute commands. This is slightly complicated due to the way input handling is wit

## Concept

When we connect to the server, we are running in a restricted shell, with very few commands available to us: We can tell that some characters have been blacklisted by using them with a comment, e.g.: From this we can determine that attacking the programs we are allowed to access directly is not likely to be fruitful, as all of those programs listed will require at least a - character to be exploited. Instead, attempting to attack the shell itself, it doesn't take long to see that a ; is allowed: This allows us to run commands outside of the restricted shell: Now we just need to find a program that will let us execute commands. This is slightly complicated due to the way input handling is wit

## Objective

Reproduce the documented solution for Baby Shock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat

## Phases

### exploitation: Solution

When we connect to the server, we are running in a restricted shell, with very few commands available to us: We can tell that some characters have been blacklisted by using them with a comment, e.g.: From this we can determine that attacking the programs we are allowed to access directly is not likely to be fruitful, as all of those programs listed will require at least a - character to be exploited. Instead, attempting to attack the shell itself, it doesn't take long to see that a ; is allowed:

```bash
connected!
welcome to Baby shock, doo, doo, doo, doo, doo, doo!!!
help
Available Commands:
pwd ls mkdir netstat sort printf exit help id mount df du find history touch
vim
bad command: vim
```

### exploitation: Solution (command 2)

When we connect to the server, we are running in a restricted shell, with very few commands available to us: We can tell that some characters have been blacklisted by using them with a comment, e.g.: From this we can determine that attacking the programs we are allowed to access directly is not likely to be fruitful, as all of those programs listed will require at least a - character to be exploited. Instead, attempting to attack the shell itself, it doesn't take long to see that a ; is allowed:

```bash
id # foo
uid=1128 gid=2020
id # -
bad command: id # -
```

### exploitation: Solution (command 3)

When we connect to the server, we are running in a restricted shell, with very few commands available to us: We can tell that some characters have been blacklisted by using them with a comment, e.g.: From this we can determine that attacking the programs we are allowed to access directly is not likely to be fruitful, as all of those programs listed will require at least a - character to be exploited. Instead, attempting to attack the shell itself, it doesn't take long to see that a ; is allowed:

```bash
id # ;
uid=1128 gid=2020
```

## Source

- Repository: `FrenchRoomba/ctf-writeup-HITCON-CTF-2020`
- Path: `baby-shock/README.md`
- Commit: `0cfe3b00bd27a0fdef49e9bd233914674475bf3c`
- URL: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/baby-shock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
