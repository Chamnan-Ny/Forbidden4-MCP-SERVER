# Level1 >2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7E2982D2195E24A`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: Level1->2.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level1->2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan1 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan1 over ssh on Port 2223: This time we have a file named check in our home directory which appears to be an executable: In such situations it's usually a good idea to check for any human-readable strings in the executable by using the strings command: This gives some interesting strings but nothing that appears to be a password. One interesting cadidate is the word love, but if we try to enter this as the password it is rejected. Next thing we can try is to use ltrace to determine the library calls that the executable is making: We try entering a dummy password of test and we can see that the executable is running a String Compare (strcmp) of the first three letters of the password we entered to the string sex, before giving us a "Wrong Password" output. This means that the program is exp

## Concept

Username: leviathan1 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan1 over ssh on Port 2223: This time we have a file named check in our home directory which appears to be an executable: In such situations it's usually a good idea to check for any human-readable strings in the executable by using the strings command: This gives some interesting strings but nothing that appears to be a password. One interesting cadidate is the word love, but if we try to enter this as the password it is rejected. Next thing we can try is to use ltrace to determine the library calls that the executable is making: We try entering a dummy password of test and we can see that the executable is running a String Compare (strcmp) of the first three letters of the password we entered to the string sex, before giving us a "Wrong Password" output. This means that the program is exp

## Objective

Reproduce the documented solution for Level1 >2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings, file, ltrace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ssh leviathan1@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** leviathan1@gibson:~$ ls -la
total 36
drwxr-xr-x  2 root       root        4096 Oct  5  2023 .
drwxr-xr-x 83 root       root        4096 Oct  5  2023 ..
-rw-r--r--  1 root       root         220 Jan  6  2022 .bash_logout
-rw-r--r--  1 root       root        3771 Jan  6  2022 .bashrc
-r-sr-x---  1 leviathan2 leviathan1 15072 Oct  5  2023 check
-rw-r--r--  1 root       root         807 Jan  6  2022 .profile
leviathan1@gibson:~$ file check
check: setuid ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.2, BuildID[sha1]=c7acb418cff514a706855be5cb59e985ca67b6d3, for GNU/Linux 3.2.0, not stripped

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
leviathan1@gibson:~$ ./check
password:
test
Wrong password, Good Bye ...
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** leviathan1@gibson:~$ strings check

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
leviathan1@gibson:~$ ltrace ./check
__libc_start_main(0x80491e6, 1, 0xffffd6a4, 0 
printf("password: ")                                                                                                             = 10
getchar(0xf7fbe4a0, 0xf7fd6f90, 0x786573, 0x646f67password: test
)                                                                              = 116
getchar(0xf7fbe4a0, 0xf7fd6f74, 0x786573, 0x646f67)                                                                              = 101
getchar(0xf7fbe4a0, 0xf7fd6574, 0x786573, 0x646f67)                                                                              = 115
strcmp("tes", "sex")                                                                                                             = 1
puts("Wrong password, Good Bye ..."Wrong password, Good Bye ...
)                                                                                             = 29
+++ exited (status 0) +++
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
leviathan1@gibson:~$ ./check
password: sex
whoami
leviathan2
```

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `Level1->2.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level1->2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
