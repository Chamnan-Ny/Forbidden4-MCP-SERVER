# Welcome

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F50935928EB6BC08`
> Repository: FrenchRoomba/ctf-writeup-HITCON-CTF-2020
> Original path: welcome/README.md
> Source: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/welcome/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

It's a reverse challenge. ssh welcome@{target_ip} password: <REDACTED_SECRET>

## Concept

It's a reverse challenge. ssh welcome@{target_ip} password: <REDACTED_SECRET>

## Objective

Reproduce the documented solution for Welcome and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

1. SSH into the target with the password hitconctf

```bash
ssh welcome@{target_ip}
```

### exploitation: Solution (command 2)

1. SSH into the target with the password hitconctf

Documented artifact:
(@@) (  ) (@)  ( )  @@    ()    @     O     @     O      @
                 (   )
             (@@@@)
          (    )
        (@@@)
      ====        ________                ___________
  _D _|  |_______/        \__I_I_____===__|_________|
   |(_)---  |   H\________/ |   |        =|___ ___|      _________________
   /     |  |   H  |  |     |   |         ||_| |_||     _|                \_____A
  |      |  |   H  |__--------------------| [___] |   =|                        |
  | ________|___H__/__|_____/[][]~\_______|       |   -|                        |
  |/ |   |-----------I_____I [][] []  D   |=======|____|________________________|_
__/ =| o |=-~~\  /~~\  /~~\  /~~\ ____Y___________|__|__________________________|_
 |/-=|___|=    ||    ||    ||    |_____/~\___/          |_D__D__D_|  |_D__D__D_|
  \_/      \_O=====O=====O=====O/      \_/               \_/   \_/    \_/   \_/

### exploitation: Solution (command 3)

1. SSH into the target with the password hitconctf

```bash
sl
flag
```

## Source

- Repository: `FrenchRoomba/ctf-writeup-HITCON-CTF-2020`
- Path: `welcome/README.md`
- Commit: `0cfe3b00bd27a0fdef49e9bd233914674475bf3c`
- URL: https://github.com/FrenchRoomba/ctf-writeup-HITCON-CTF-2020/blob/0cfe3b00bd27a0fdef49e9bd233914674475bf3c/welcome/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
