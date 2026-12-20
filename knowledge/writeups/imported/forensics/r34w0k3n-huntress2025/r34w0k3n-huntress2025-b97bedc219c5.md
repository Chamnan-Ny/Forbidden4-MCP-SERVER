# 01 Darcy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-280CB7C6F97C751B`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 20/01 - Darcy.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2020/01%20-%20Darcy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Forensics Author: John Hammond Extracting the challenge archive gave me a few hundred files in a directory structure that reminded me of git: Solve method number one was to download the appropriate darcs binary and search the logs that way: Solve method number two was to simply do a recursive grep: Flag: <REDACTED_FLAG> Files: darcy.tar.gz

## Concept

Category: Forensics Author: John Hammond Extracting the challenge archive gave me a few hundred files in a directory structure that reminded me of git: Solve method number one was to download the appropriate darcs binary and search the logs that way: Solve method number two was to simply do a recursive grep: Flag: <REDACTED_FLAG> Files: darcy.tar.gz

## Objective

Reproduce the documented solution for 01 Darcy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

john, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ls -lha _darcs
total 622K
drwxrwxrwx 1 root root 4.0K Oct 20 09:05 .
drwxrwxrwx 1 root root  40K Oct 20 09:06 ..
-rwxrwxrwx 1 root root   15 Oct 20 09:05 format
-rwxrwxrwx 1 root root  95K Oct 20 09:05 hashed_inventory
-rwxrwxrwx 1 root root   72 Oct 20 09:05 index
-rwxrwxrwx 1 root root   72 Oct 20 09:05 index.old
drwxrwxrwx 1 root root 160K Oct 20 09:05 inventories
drwxrwxrwx 1 root root 160K Oct 20 09:05 patches
drwxrwxrwx 1 root root    0 Oct 20 09:05 prefs
drwxrwxrwx 1 root root 160K Oct 20 09:05 pristine.hashed
-rwxrwxrwx 1 root root   14 Oct 20 09:05 rebase
-rwxrwxrwx 1 root root   74 Oct 20 09:05 tentative_pristine

ls -lha .
total 81M
drwxrwxrwx 1 root root  40K Oct 20 09:06 .
drwxrwxrwx 1 root root 8.0K Oct 28 17:24 ..
-rwxrwxrwx 1 root root   65 Oct 20 09:05 00413a24ab3f932d
-rwxrwxrwx 1 root root   65 Oct 20 09:05 00871c0644d141de
-rwxrwxrwx 1 root root   65 Oct 20 09:05 0200211f20a671f8
-rwxrwxrwx 1 root root   65 Oct 20 09:05 03bd86ff49259ecd
-rwxrwxrwx 1 root root   65 Oct 20 09:05 04d12273f8f20ffc
-rwxrwxrwx 1 root root   65 Oct 20 09:05 04d57686cd1c4a05
-rwxrwxrwx 1 root root   65 Oct 20 09:05 0569d29365e77449
-rwxrwxrwx 1 root root   65 Oct 20 09:05 0644e12a526120b9
...
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
D:\Virtual\Shared\huntress\darcy>.\darcs.exe log -p flag
patch b7b8767c2e09faf049a37d74315325f34e9d0fd8
Author: ctf@ctf.huntress.com
Date:   Tue Sep 30 02:18:27 Eastern Daylight Time 2025
  * routine update; details: <REDACTED_FLAG>

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
grep -nri 'flag' .
./_darcs/hashed_inventory:1202:[routine update; details: <REDACTED_FLAG>
./_darcs/prefs/boring:3:# out during `darcs add`, or when the `--look-for-adds` flag is passed
```

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 20/01 - Darcy.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2020/01%20-%20Darcy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
