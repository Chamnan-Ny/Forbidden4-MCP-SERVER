# Level4 >5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61594BD555F28DE4`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: Level4->5.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level4->5.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan4 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan4 over ssh on Port 2223: Looking at the contents of our home directory, this time we find a hidden folder called .trash that belongs to the leviathan4 user group: This gives us the corresponding ASCII string: 0dyxT7F4QD and we can succesfully confirm that this is the password for leviathan5.

## Concept

Username: leviathan4 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan4 over ssh on Port 2223: Looking at the contents of our home directory, this time we find a hidden folder called .trash that belongs to the leviathan4 user group: This gives us the corresponding ASCII string: 0dyxT7F4QD and we can succesfully confirm that this is the password for leviathan5.

## Objective

Reproduce the documented solution for Level4 >5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings, file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ssh leviathan4@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** leviathan4@gibson:~$ ls -la
total 24
drwxr-xr-x  3 root root       4096 Apr 10 14:23 .
drwxr-xr-x 83 root root       4096 Apr 10 14:24 ..
-rw-r--r--  1 root root        220 Mar 31  2024 .bash_logout
-rw-r--r--  1 root root       3771 Mar 31  2024 .bashrc
-rw-r--r--  1 root root        807 Mar 31  2024 .profile
dr-xr-x---  2 root leviathan4 4096 Apr 10 14:23 .trash

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** leviathan4@gibson:~$ ls -la .trash/
total 24
dr-xr-x--- 2 root       leviathan4  4096 Apr 10 14:23 .
drwxr-xr-x 3 root       root        4096 Apr 10 14:23 ..
-r-sr-x--- 1 leviathan5 leviathan4 14940 Apr 10 14:23 bin
leviathan4@gibson:~$ ls -la .trash/bin
-r-sr-x--- 1 leviathan5 leviathan4 14940 Apr 10 14:23 .trash/bin

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
leviathan4@gibson:~$ ls -la .trash/bin
-r-sr-x--- 1 leviathan5 leviathan4 14940 Apr 10 14:23 .trash/bin
leviathan4@gibson:~$ ./.trash/bin
00110000 01100100 01111001 01111000 01010100 00110111 01000110 00110100 01010001 01000100 00001010
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
[
  { "op": "From Binary",
    "args": ["Space", 8] }
]

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `Level4->5.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level4->5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
