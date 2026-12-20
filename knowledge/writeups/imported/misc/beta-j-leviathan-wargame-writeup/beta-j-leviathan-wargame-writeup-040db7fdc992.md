# Level3 >4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF67E546F49DC16D`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: Level3->4.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level3->4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan3 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan3 over ssh on Port 2223: WOW! This is almost too easy - once again the executable is using string-compare function (strcmp) to compare our input to a fixed string snlprintf - so that must be our password!

## Concept

Username: leviathan3 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan3 over ssh on Port 2223: WOW! This is almost too easy - once again the executable is using string-compare function (strcmp) to compare our input to a fixed string snlprintf - so that must be our password!

## Objective

Reproduce the documented solution for Level3 >4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, ltrace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ssh leviathan3@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** leviathan3@gibson:~$ ls -la
total 40
drwxr-xr-x  2 root       root        4096 Apr 10 14:23 .
drwxr-xr-x 83 root       root        4096 Apr 10 14:24 ..
-rw-r--r--  1 root       root         220 Mar 31  2024 .bash_logout
-rw-r--r--  1 root       root        3771 Mar 31  2024 .bashrc
-r-sr-x---  1 leviathan4 leviathan3 18100 Apr 10 14:23 level3
-rw-r--r--  1 root       root         807 Mar 31  2024 .profile

leviathan3@gibson:~$ ./level3
Enter the password> test
bzzzzzzzzap. WRONG

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
leviathan3@gibson:~$ ltrace ./level3
__libc_start_main(0x80490ed, 1, 0xffffd494, 0 
strcmp("h0no33", "kakaka")                                                                                                       = -1
printf("Enter the password> ")                                                                                                   = 20
fgets(Enter the password> test
"test\n", 256, 0xf7fae5c0)                                                                                                 = 0xffffd26c
strcmp("test\n", "snlprintf\n")                                                                                                  = 1
puts("bzzzzzzzzap. WRONG"bzzzzzzzzap. WRONG
)                                                                                                       = 19
+++ exited (status 0) +++
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** leviathan3@gibson:~$ ./level3
Enter the password> snlprintf
[You've got shell]!
$ cat /etc/leviathan_pass/leviathan4
WG1egElCvO

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `Level3->4.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level3->4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
