# baiby-pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CD0318D31DB7CCE`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/baiby-pwn/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

분야: PWN 설명: tainy bainary 바이너리: baiby-pwn 보호 기법: Partial RELRO, Canary, NX, No PIE, SHSTK/IBT note 제공 런타임: Ubuntu 24.04, glibc 2.39

## Concept

분야: PWN 설명: tainy bainary 바이너리: baiby-pwn 보호 기법: Partial RELRO, Canary, NX, No PIE, SHSTK/IBT note 제공 런타임: Ubuntu 24.04, glibc 2.39

## Objective

Reproduce the documented solution for baiby-pwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 취약점
- 1. 64바이트 raw write
- 1. 64바이트 raw write (command 2)
- 2. FSOP 임의 읽기

## Tools

python

## Phases

### analysis: 취약점

arr는 8개 원소뿐이지만 i에 대한 검사 없이 qword 쓰기를 수행한다. No PIE이므로 다음 음수 인덱스가 고정된다.

```c
case 1:
    i = getval();
    v = getval();
    arr[i] = v;
    break;
```

### analysis: 1. 64바이트 raw write

memset@GOT를 0x401231로 보내면 다음 코드가 실행된다. setbuf@GOT를 0x4011e2로 보내면 rax를 목적지로 사용하는 다음 조각과 연결된다. opcode 2가 설정한 rdx = 0x40이 그대로 남으므로 결과는 read(0, *stdout_copy, 0x40)이다. 뒤이어 getval의 카나리 검사가 실패하지만, stack_chk_fail@GOT를 0x401259로 바꾸어 둬 같은 main 프레임의 루프로 돌아간다.

```asm
mov rax, [stdout]
mov esi, 0
mov rdi, rax
call setbuf@plt
```

### analysis: 1. 64바이트 raw write (command 2)

memset@GOT를 0x401231로 보내면 다음 코드가 실행된다. setbuf@GOT를 0x4011e2로 보내면 rax를 목적지로 사용하는 다음 조각과 연결된다. opcode 2가 설정한 rdx = 0x40이 그대로 남으므로 결과는 read(0, *stdout_copy, 0x40)이다. 뒤이어 getval의 카나리 검사가 실패하지만, stack_chk_fail@GOT를 0x401259로 바꾸어 둬 같은 main 프레임의 루프로 돌아간다.

```asm
mov rsi, rax
mov edi, 0
call read@plt
```

### analysis: 2. FSOP 임의 읽기

raw write로 실제 stdout 객체의 처음 64바이트를 다음과 같이 위조한다. vtable은 건드리지 않는다. 이후 setbuf@GOT를 원래 PLT lazy-binding stub인 0x401040으로 되돌리고 opcode 2를 실행하면 진짜 setbuf(stdout, NULL)이 호출된다. 내부 flush가 [target, target + size)를 표준 출력으로 내보낸다. _IO_USER_BUF 비트는 위조한 _IO_buf_base를 free()하지 못하게 하므로 같은 연결에서 이 읽기 원시 기능을 반복할 수 있다. 이 기능으로 다음을 순서대로 읽는다. 1. 0x403fd8의 libc_start_main GOT 값으로 libc 베이스 계산 2. libc의 environ으로 스택 주소 획득 3. environ - 0x1000부터 스택을 읽어 libc_base + 0x2a1ca 검색 0x2a1ca는 제공 libc에서 libc_start_call_main이 main()을 호

**Expected:** _flags         = 0xfbad1801  (_IO_CURRENTLY_PUTTING | _IO_USER_BUF 포함)
_IO_read_ptr   = target
_IO_read_end   = target
_IO_read_base  = target
_IO_write_base = target
_IO_write_ptr  = target + size
_IO_write_end  = target + size
_IO_buf_base   = target

### analysis: 재현

호스트와 포트가 바뀌었다면 다음처럼 지정한다. 제공 libc를 로드한 네이티브 로컬 서비스에서 ASLR이 서로 다른 두 실행 모두 libc 베이스, environ, 저장 RIP를 찾아 /etc/hostname을 읽는 데 성공했다.

```bash
python3 solve.py
```

### analysis: 재현 (command 2)

호스트와 포트가 바뀌었다면 다음처럼 지정한다. 제공 libc를 로드한 네이티브 로컬 서비스에서 ASLR이 서로 다른 두 실행 모두 libc 베이스, environ, 저장 RIP를 찾아 /etc/hostname을 읽는 데 성공했다.

```bash
python3 solve.py --host tcp.flagyard.com --port PORT
```

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/baiby-pwn/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/baiby-pwn/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
