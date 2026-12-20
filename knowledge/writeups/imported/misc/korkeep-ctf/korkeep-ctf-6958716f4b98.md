# Exercise Docker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7B17B90B37ADC65`
> Repository: korkeep/CTF
> Original path: level1/Exercise Docker/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Exercise%20Docker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/876 Docker 실습을 위한 문제입니다. 주어진 Dockerfile을 빌드하여 이미지를 생성하고 컨테이너를 실행해 보세요!

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/876 Docker 실습을 위한 문제입니다. 주어진 Dockerfile을 빌드하여 이미지를 생성하고 컨테이너를 실행해 보세요!

## Objective

Reproduce the documented solution for Exercise Docker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

socat, docker

## Phases

### exploitation: Solve

1. docker build 명령어를 통해 docker 파일 빌드 2. 빌드된 docker 이미지 확인 3. 실행중인 컨테이너 확인 4. 실행중인 컨테이너에 접속 5. 컨테이너 종료, 컨테이너 삭제, 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/876$ sudo docker build -t 876 .
```

**Expected:** ubuntu@ubuntu:~/dreamhack/876$ sudo docker exec -it 876 bash
chall@fbea6f5debc9:~$ ll
total 40
drwxr-x--- 1 root chall  4096 Feb 27 12:32 ./
drwxr-xr-x 1 root root   4096 Feb 27 12:32 ../
-rw-r--r-- 1 root chall   220 Feb 27 12:32 .bash_logout
-rw-r--r-- 1 root chall  3771 Feb 27 12:32 .bashrc
-rw-r--r-- 1 root chall   807 Feb 27 12:32 .profile
-rwxr-xr-x 1 root chall 15960 Mar 31  2023 chall*
-r--r----- 1 root chall    19 Mar 31  2023 flag
chall@fbea6f5debc9:~$ cat flag
<REDACTED_FLAG>

### exploitation: Solve (command 2)

1. docker build 명령어를 통해 docker 파일 빌드 2. 빌드된 docker 이미지 확인 3. 실행중인 컨테이너 확인 4. 실행중인 컨테이너에 접속 5. 컨테이너 종료, 컨테이너 삭제, 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/876$ sudo docker images
REPOSITORY   TAG       IMAGE ID       CREATED          SIZE
876          latest    9b85c96bc742   13 seconds ago   139MB
ubuntu       22.04     a24be041d957   4 weeks ago      77.9MB
```

**Expected:** ubuntu@ubuntu:~/dreamhack/876$ sudo docker exec -it 876 bash
chall@fbea6f5debc9:~$ ll
total 40
drwxr-x--- 1 root chall  4096 Feb 27 12:32 ./
drwxr-xr-x 1 root root   4096 Feb 27 12:32 ../
-rw-r--r-- 1 root chall   220 Feb 27 12:32 .bash_logout
-rw-r--r-- 1 root chall  3771 Feb 27 12:32 .bashrc
-rw-r--r-- 1 root chall   807 Feb 27 12:32 .profile
-rwxr-xr-x 1 root chall 15960 Mar 31  2023 chall*
-r--r----- 1 root chall    19 Mar 31  2023 flag
chall@fbea6f5debc9:~$ cat flag
<REDACTED_FLAG>

### exploitation: Solve (command 3)

1. docker build 명령어를 통해 docker 파일 빌드 2. 빌드된 docker 이미지 확인 3. 실행중인 컨테이너 확인 4. 실행중인 컨테이너에 접속 5. 컨테이너 종료, 컨테이너 삭제, 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/876$ sudo docker ps
CONTAINER ID   IMAGE     COMMAND                  CREATED          STATUS          PORTS      NAMES
fbea6f5debc9   876       "/bin/sh -c 'socat -…"   46 seconds ago   Up 44 seconds   2222/tcp   876
```

**Expected:** ubuntu@ubuntu:~/dreamhack/876$ sudo docker exec -it 876 bash
chall@fbea6f5debc9:~$ ll
total 40
drwxr-x--- 1 root chall  4096 Feb 27 12:32 ./
drwxr-xr-x 1 root root   4096 Feb 27 12:32 ../
-rw-r--r-- 1 root chall   220 Feb 27 12:32 .bash_logout
-rw-r--r-- 1 root chall  3771 Feb 27 12:32 .bashrc
-rw-r--r-- 1 root chall   807 Feb 27 12:32 .profile
-rwxr-xr-x 1 root chall 15960 Mar 31  2023 chall*
-r--r----- 1 root chall    19 Mar 31  2023 flag
chall@fbea6f5debc9:~$ cat flag
<REDACTED_FLAG>

## Source

- Repository: `korkeep/CTF`
- Path: `level1/Exercise Docker/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/Exercise%20Docker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
