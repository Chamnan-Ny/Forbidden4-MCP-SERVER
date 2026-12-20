# Level5 >6

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CEC850C10CA5092`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: Level5->6.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level5->6.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan5 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan5 over ssh on Port 2223: If you've been following along from the previous levels, the next steps to take should be quite clear by now... It looks like the leviathan5 is attempting to return the contents of /tmp/file.log, but it's not finding the file and returniogn an error. We need to figure out a way of tricking the executable to return the contents of /etc/leviathan_pass/leviathan6 instead. How do we do that? Well, by creating a symlink of course! We can create a symbolic link that points /tmp/file.log to /etc/leviathan_pass/leviathan6, this way, when the executable looks for /tmp/file.log it will follow the symlink and return the contents of leviathan6 instead. Keep in mind that with the SUID bit, leviathan5 is running with the user priviliges of leviathan6, which has read access to

## Concept

Username: leviathan5 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan5 over ssh on Port 2223: If you've been following along from the previous levels, the next steps to take should be quite clear by now... It looks like the leviathan5 is attempting to return the contents of /tmp/file.log, but it's not finding the file and returniogn an error. We need to figure out a way of tricking the executable to return the contents of /etc/leviathan_pass/leviathan6 instead. How do we do that? Well, by creating a symlink of course! We can create a symbolic link that points /tmp/file.log to /etc/leviathan_pass/leviathan6, this way, when the executable looks for /tmp/file.log it will follow the symlink and return the contents of leviathan6 instead. Keep in mind that with the SUID bit, leviathan5 is running with the user priviliges of leviathan6, which has read access to

## Objective

Reproduce the documented solution for Level5 >6 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ssh leviathan5@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** leviathan5@gibson:~$ ls -la
total 36
drwxr-xr-x  2 root       root        4096 Apr 10 14:23 .
drwxr-xr-x 83 root       root        4096 Apr 10 14:24 ..
-rw-r--r--  1 root       root         220 Mar 31  2024 .bash_logout
-rw-r--r--  1 root       root        3771 Mar 31  2024 .bashrc
-r-sr-x---  1 leviathan6 leviathan5 15144 Apr 10 14:23 leviathan5
-rw-r--r--  1 root       root         807 Mar 31  2024 .profile
leviathan5@gibson:~$ ./leviathan5
Cannot find /tmp/file.log

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** leviathan5@gibson:~$ ln -s /etc/leviathan_pass/leviathan6 /tmp/file.log
leviathan5@gibson:~$ ./leviathan5
szo7HDB88w

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `Level5->6.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/Level5->6.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
