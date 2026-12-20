# CrabME

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8408F56835D9967F`
> Repository: korkeep/CTF
> Original path: level2/CrabME/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level2/CrabME/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF
**Difficulty:** 

## Description

1. Docker 또는 chroot로 환경 맞추기 2. main 함수 흐름 분석 3. hcd4f696ca0582a82 함수 실행 흐름 분석 4. IDA Pro에서 메모리 덤프 (Python 입력 사용) 5. 빅엔디언으로 결과 변환 (little_to_big.py) 6. 디코드 스크립트 실행 (little_to_big.py)

## Concept

1. Docker 또는 chroot로 환경 맞추기 2. main 함수 흐름 분석 3. hcd4f696ca0582a82 함수 실행 흐름 분석 4. IDA Pro에서 메모리 덤프 (Python 입력 사용) 5. 빅엔디언으로 결과 변환 (little_to_big.py) 6. 디코드 스크립트 실행 (little_to_big.py)

## Objective

Reproduce the documented solution for CrabME and recover the flag.

## Prerequisites

- Install: apt install -y build-essential gdb ltrace strace patchelf

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CrabME
- CrabME (command 2)
- CrabME (command 3)

## Tools

python, gdb, ltrace, strace, docker

## Phases

### analysis: CrabME

1. Docker 또는 chroot로 환경 맞추기 2. main 함수 흐름 분석 3. hcd4f696ca0582a82 함수 실행 흐름 분석 4. IDA Pro에서 메모리 덤프 (Python 입력 사용) 5. 빅엔디언으로 결과 변환 (little_to_big.py) 6. 디코드 스크립트 실행 (little_to_big.py)

```bash
# Docker 설치되어 있다고 가정
# --rm: 컨테이너가 종료되면 자동 삭제
# -it: 인터랙티브 모드, 터미널 할당 (셸 환경 제공)
# -v $(pwd):/chal: 호스트($(pwd))와 컨테이너(:/chal)를 바인드
# ubuntu:22.04: 사용하려는 도커 이미지
docker run --rm -it -v $(pwd):/chal ubuntu:22.04

# 컨테이너 안에서 필요한 도구 설치
apt update
apt install -y build-essential gdb ltrace strace patchelf

# 실행
cd /chal
./chal
```

### analysis: CrabME (command 2)

1. Docker 또는 chroot로 환경 맞추기 2. main 함수 흐름 분석 3. hcd4f696ca0582a82 함수 실행 흐름 분석 4. IDA Pro에서 메모리 덤프 (Python 입력 사용) 5. 빅엔디언으로 결과 변환 (little_to_big.py) 6. 디코드 스크립트 실행 (little_to_big.py)

```c
std::io::stdio::_print(...) // 사용자에게 입력을 요청하는 메시지를 출력

std::io::stdio::stdin::read_line(...) // 표준 입력으로 문자열(플래그)을 입력받음

core::str::_$LT$impl$u20$str$GT$::trim_matches(...) // 개행 문자 제거 등 트리밍

if (v3 != 64) goto fail; // 입력 문자열 길이가 정확히 64 바이트인지 확인

while (v5 != 64) { UTF-8 디코딩, if (문자가 숫자(0~9) 또는 a~f가 아니면 fail) } // 플래그 문자열이 hex 문자 (0-9, a-f)만 포함하고 있는지 확인

chal::hex_to_u32_vec::hc1b549ac35b36e7d(&v16, v4); // 64 hex characters → 32 bytes → 32 / 4 = 8개의 u32 값으로 변환하는 함수, 예: "deadbeef" → [0xdeadbeef]

if (__OFSUB__(0LL, v16)) goto fail; // 변환 결과가 없거나 문제가 있으면 종료

if (!chal::flagchecker::hcd4f696ca0582a82(&v16)) goto fail; // 가장 핵심. 변환된 u32[] 배열을 바탕으로 검증하는 로직

chal::success::h815dd63f4db175f9(v4); // 성공 시 메시지 출력
```

### analysis: CrabME (command 3)

1. Docker 또는 chroot로 환경 맞추기 2. main 함수 흐름 분석 3. hcd4f696ca0582a82 함수 실행 흐름 분석 4. IDA Pro에서 메모리 덤프 (Python 입력 사용) 5. 빅엔디언으로 결과 변환 (little_to_big.py) 6. 디코드 스크립트 실행 (little_to_big.py)

```c
if (a1[2] != 32) chal::fail::h17a611a0a5b7ce46(); // **32개의 u32 (== 4바이트 정수)**가 있어야 통과

(((((8 * v5 & 8 | (v5 >> 1) & 1) + 4 * (v5 & 4)) | (v5 >> 2) & 2 | 8 * v5 & 0x80)
+ 2 * (v5 & 0x20)) | (v5 >> 4) & 4 | (v5 >> 2) & 0x20) ^ 0x63) + 34 // v5의 각 비트들에 대해 마스킹, 쉬프팅, AND/OR 연산, 마지막에 ^ 0x63 하고 + 34
```

## Source

- Repository: `korkeep/CTF`
- Path: `level2/CrabME/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level2/CrabME/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
