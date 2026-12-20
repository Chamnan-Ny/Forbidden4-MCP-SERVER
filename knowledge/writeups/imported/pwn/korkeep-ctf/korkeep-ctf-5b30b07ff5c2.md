# shell basic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F52D09E2F1F5D7B7`
> Repository: korkeep/CTF
> Original path: level1/shell_basic/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/shell_basic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/410 입력한 셸코드를 실행하는 프로그램이 서비스로 등록되어 작동하고 있습니다. main 함수가 아닌 다른 함수들은 execve, execveat 시스템 콜을 사용하지 못하도록 하며, 풀이와 관련이 없는 함수입니다. flag 파일의 위치와 이름은 /home/shell_basic/flag_name_is_loooooong입니다.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/410 입력한 셸코드를 실행하는 프로그램이 서비스로 등록되어 작동하고 있습니다. main 함수가 아닌 다른 함수들은 execve, execveat 시스템 콜을 사용하지 못하도록 하며, 풀이와 관련이 없는 함수입니다. flag 파일의 위치와 이름은 /home/shell_basic/flag_name_is_loooooong입니다.

## Objective

Reproduce the documented solution for shell basic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 함수 시그니처:

## Tools

python, pwntools

## Phases

### analysis: **함수 시그니처:**

pathname: 실행할 프로그램의 경로를 지정하는 문자열입니다. argv: 프로그램에 전달할 인자 배열입니다. argv[0]은 일반적으로 프로그램의 이름이 됩니다. envp: 프로그램에 전달할 환경 변수 배열입니다.

```c
int execve(const char *pathname, char *const argv[], char *const envp[]);
```

## Source

- Repository: `korkeep/CTF`
- Path: `level1/shell_basic/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/shell_basic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
