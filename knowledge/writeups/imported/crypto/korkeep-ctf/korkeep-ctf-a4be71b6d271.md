# Exercise SSH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF5AA06699DAE38C`
> Repository: korkeep/CTF
> Original path: level1/Exercise SSH/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Exercise%20SSH/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/875 SSH 실습을 위한 문제입니다. 문제 서버에 SSH로 접속하세요!

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/875 SSH 실습을 위한 문제입니다. 문제 서버에 SSH로 접속하세요!

## Objective

Reproduce the documented solution for Exercise SSH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)

## Phases

### exploitation: Solve

1. 문제에서 주어진 접속정보를 활용해 호스트에 ssh를 통해 접속 2. cat 명령을 활용해 flag 획득

```bash
┌──(root💀kali)-[~/dreamhack]
└─# ssh chall@host1.dreamhack.games -p 17508                                                                     1 ⨯ 1 ⚙

The authenticity of host '[host1.dreamhack.games]:17508 ([{target_ip}]:17508)' can't be established.
ECDSA key fingerprint is SHA256:2d9VnfCvgLWDQYj9RxnmsXtv5AlQvyMhvuWDebFbuIs.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[host1.dreamhack.games]:17508,[{target_ip}]:17508' (ECDSA) to the list of known hosts.
chall@host1.dreamhack.games's password:
```

**Expected:** chall@localhost:~$ ll
total 36
drwxr-x--- 1 chall chall    4096 Feb 26 03:00 ./
drwxr-xr-x 1 root  root     4096 Apr  4  2023 ../
-rw-r--r-- 1 chall chall     220 Apr  4  2023 .bash_logout
-rw-r--r-- 1 chall chall    3771 Apr  4  2023 .bashrc
drwx------ 2 chall chall    4096 Feb 26 03:00 .cache/
-rw-r--r-- 1 chall chall     851 Apr  4  2023 .profile
drwxr-xr-x 2 root  root     4096 Apr  4  2023 bin/
-rwxr-xr-x 1 root  beginner   21 Apr  4  2023 flag*

### exploitation: Solve (command 2)

1. 문제에서 주어진 접속정보를 활용해 호스트에 ssh를 통해 접속 2. cat 명령을 활용해 flag 획득

```bash
chall@localhost:~$ cat flag
<REDACTED_FLAG>
```

**Expected:** chall@localhost:~$ ll
total 36
drwxr-x--- 1 chall chall    4096 Feb 26 03:00 ./
drwxr-xr-x 1 root  root     4096 Apr  4  2023 ../
-rw-r--r-- 1 chall chall     220 Apr  4  2023 .bash_logout
-rw-r--r-- 1 chall chall    3771 Apr  4  2023 .bashrc
drwx------ 2 chall chall    4096 Feb 26 03:00 .cache/
-rw-r--r-- 1 chall chall     851 Apr  4  2023 .profile
drwxr-xr-x 2 root  root     4096 Apr  4  2023 bin/
-rwxr-xr-x 1 root  beginner   21 Apr  4  2023 flag*

## Source

- Repository: `korkeep/CTF`
- Path: `level1/Exercise SSH/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Exercise%20SSH/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
