# level0 >1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-289CEF615E8D2157`
> Repository: beta-j/Leviathan-Wargame-Writeup
> Original path: level0->1.md
> Source: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/level0->1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username: leviathan0 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan0 over ssh on Port 2223: At first glance it looks like we're in an empty directory /home/leviathan0 However we can take a better look by using ls with the -la switch to show hidden files and directories: It looks like our user; leviathan0 has access to the hidden directory .backup. So we can have a look at it's contents: The .backups directory contains a file called bookmarks.html. From the size of the file it looks pretty large so let's have a quick peek at what it contains: This appears to be an html file containing a list of URLs and the associated text descriptions. Maybe we can find something related to a password in here? We can pipe the output to a grep pass command which will only display lines that contain the text string pass: And there it is! We can see that the password for l

## Concept

Username: leviathan0 Password: <REDACTED_SECRET> We start off the challenge by logging in as Leviathan0 over ssh on Port 2223: At first glance it looks like we're in an empty directory /home/leviathan0 However we can take a better look by using ls with the -la switch to show hidden files and directories: It looks like our user; leviathan0 has access to the hidden directory .backup. So we can have a look at it's contents: The .backups directory contains a file called bookmarks.html. From the size of the file it looks pretty large so let's have a quick peek at what it contains: This appears to be an html file containing a list of URLs and the associated text descriptions. Maybe we can find something related to a password in here? We can pipe the output to a grep pass command which will only display lines that contain the text string pass: And there it is! We can see that the password for l

## Objective

Reproduce the documented solution for level0 >1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ssh leviathan0@leviathan.labs.overthewire.org -p 2223
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
leviathan0@gibson:~$ pwd
/home/leviathan0
leviathan0@gibson:~$ ls
leviathan0@gibson:~$
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** leviathan0@gibson:~$ ls -la
total 24
drwxr-xr-x  3 root       root       4096 Oct  5  2023 .
drwxr-xr-x 83 root       root       4096 Oct  5  2023 ..
drwxr-x---  2 leviathan1 leviathan0 4096 Oct  5  2023 .backup
-rw-r--r--  1 root       root        220 Jan  6  2022 .bash_logout
-rw-r--r--  1 root       root       3771 Jan  6  2022 .bashrc
-rw-r--r--  1 root       root        807 Jan  6  2022 .profile

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** leviathan0@gibson:~$ ls -la .backup/
total 140
drwxr-x--- 2 leviathan1 leviathan0   4096 Oct  5  2023 .
drwxr-xr-x 3 root       root         4096 Oct  5  2023 ..
-rw-r----- 1 leviathan1 leviathan0 133259 Oct  5  2023 bookmarks.html

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
leviathan0@gibson:~$ head -n 20 .backup/bookmarks.html

Bookmarks
Bookmarks

    Bookmarks Toolbar Folder
Add bookmarks to this folder to see them displayed on the Bookmarks Toolbar
    
    
    
    Art Department
com for Bartel artwork
Bio
Links
Creativity Killers
Teaching for Transfer of Learning
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
leviathan0@gibson:~$ cat .backup/bookmarks.html | grep pass
password to leviathan1
```

## Source

- Repository: `beta-j/Leviathan-Wargame-Writeup`
- Path: `level0->1.md`
- Commit: `88979db3d1d2c1be9d4734e752b06e4999503621`
- URL: https://github.com/beta-j/Leviathan-Wargame-Writeup/blob/88979db3d1d2c1be9d4734e752b06e4999503621/level0->1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
