# tinyCTF 2014: Valet!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-961FE70266FB0F26`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/valet/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/valet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

pwn300 accepts a port argument and starts a service listening on that port. To run it locally, use: In another window/tab, you can then connect to the service: (TODO)

## Concept

pwn300 accepts a port argument and starts a service listening on that port. To run it locally, use: In another window/tab, you can then connect to the service: (TODO)

## Objective

Reproduce the documented solution for tinyCTF 2014: Valet! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, file

## Phases

### analysis: Write-up

pwn300 accepts a port argument and starts a service listening on that port. To run it locally, use: In another window/tab, you can then connect to the service: (TODO)

```bash
unzip pwn300.zip
Archive:  pwn300.zip
  inflating: pwn300

file pwn300
pwn300: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.18, not stripped
```

### analysis: Write-up (command 2)

pwn300 accepts a port argument and starts a service listening on that port. To run it locally, use: In another window/tab, you can then connect to the service: (TODO)

```bash
./pwn300 9001
```

### analysis: Write-up (command 3)

pwn300 accepts a port argument and starts a service listening on that port. To run it locally, use: In another window/tab, you can then connect to the service: (TODO)

```bash
nc localhost 9001
Welcome to Google Gamble.
=========================

Google Gamble is easy. Guess the card drawn
from the deck and double your money! Make it all
the way to $1048576 to get a flag! Good luck!

Your current balance: 1$

Select an option:
1. Guess a card
2. Get the flag
3. Quit
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/valet/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/valet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
