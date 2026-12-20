# Level2 >3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A5086240517BEB2`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: Level2->3.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level2->3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan2 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan2 over ssh on Port 2223: The executable file has the SUID bit set and is configured to run as leviathan3 but is part of the leviathan2 group which means that we can execute it. OK - so it won't be so easy then! Let's try creating some files that we have ownership of to see how this executbale works. We know that calling a file name we have access to with ./prinfile will output the contents of that file. But what happens if we call two files at the same time? Looks like only the first file is processed. OK - so what if our file name has a space in it? This is interesting - we can see that ./printfile is trying to open a file called test and another called file.txt using /bin/cat From this output we can see that the full path is checked with access() but then /bin/cat/ tries to open a file

## Concept

Username: leviathan2 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan2 over ssh on Port 2223: The executable file has the SUID bit set and is configured to run as leviathan3 but is part of the leviathan2 group which means that we can execute it. OK - so it won't be so easy then! Let's try creating some files that we have ownership of to see how this executbale works. We know that calling a file name we have access to with ./prinfile will output the contents of that file. But what happens if we call two files at the same time? Looks like only the first file is processed. OK - so what if our file name has a space in it? This is interesting - we can see that ./printfile is trying to open a file called test and another called file.txt using /bin/cat From this output we can see that the full path is checked with access() but then /bin/cat/ tries to open a file

## Objective

Reproduce the documented solution for Level2 >3 and recover the flag.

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
ssh leviathan2@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** leviathan2@gibson:~$ ls -la
total 36
drwxr-xr-x  2 root       root        4096 Oct  5  2023 .
drwxr-xr-x 83 root       root        4096 Oct  5  2023 ..
-rw-r--r--  1 root       root         220 Jan  6  2022 .bash_logout
-rw-r--r--  1 root       root        3771 Jan  6  2022 .bashrc
-r-sr-x---  1 leviathan3 leviathan2 15060 Oct  5  2023 printfile
-rw-r--r--  1 root       root         807 Jan  6  2022 .profile
leviathan2@gibson:~$ ./printfile .bash_logout
# ~/.bash_logout: executed by bash(1) when login shell exits.

# when leaving the console clear the screen to increase privacy

if [ "$SHLVL" = 1 ]; then
    [ -x /usr/bin/clear_console ] && /usr/bin/clear_console -q
fi

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** leviathan2@gibson:~$ ./printfile /etc/leviathan_pass/leviathan3
You cant have that file...

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
leviathan2@gibson:~$ mkdir /tmp/mydir
leviathan2@gibson:~$ echo "test1" > /tmp/mydir/test1.txt
leviathan2@gibson:~$ echo "test2"> /tmp/mydir/test2.txt
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** leviathan2@gibson:~$ ./printfile /tmp/mydir/test1.txt /tmp/mydir/test2.txt
test1

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
leviathan2@gibson:~$ echo "test3" > /tmp/mydir/"test file.txt"
leviathan2@gibson:~$ ./printfile /tmp/mydir/"test file.txt"
/bin/cat: /tmp/mydir/test: No such file or directory
/bin/cat: file.txt: No such file or directory
```

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `Level2->3.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level2->3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
