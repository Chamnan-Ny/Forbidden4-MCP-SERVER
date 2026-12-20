# blue whale

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4E7F78A16EC4CB8`
> Repository: korkeep/CTF
> Original path: level1/blue-whale/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/blue-whale/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/853 Docker의 Dive 기능을 이용해서 이미지를 분석하여 플래그를 획득하세요.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/853 Docker의 Dive 기능을 이용해서 이미지를 분석하여 플래그를 획득하세요.

## Objective

Reproduce the documented solution for blue whale and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

docker

## Phases

### exploitation: Solve

1. snap으로 Dive설치 2. Docker 이미지 빌드 3. Dive로 이미지 분석 4. 플래그 획득 5. 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/853$ snap install dive
```

### exploitation: Solve (command 2)

1. snap으로 Dive설치 2. Docker 이미지 빌드 3. Dive로 이미지 분석 4. 플래그 획득 5. 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/853$ sudo docker pull dreamhackofficial/blue-whale
```

### exploitation: Solve (command 3)

1. snap으로 Dive설치 2. Docker 이미지 빌드 3. Dive로 이미지 분석 4. 플래그 획득 5. 이미지 삭제

```bash
ubuntu@ubuntu:~/dreamhack/853$ dive dreamhackofficial/blue-whale:1
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/blue-whale/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/blue-whale/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
