# 2025 SSD CTF - Dirty VM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51B5629657E87431`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: REV/Dirty_VM/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/Dirty_VM/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

해당 문제는 암호화를 진행하는 opcode를 분석하여 이미 암호화 된 flag를 복호화하는 문제이다.

## Concept

해당 문제는 암호화를 진행하는 opcode를 분석하여 이미 암호화 된 flag를 복호화하는 문제이다.

## Objective

Reproduce the documented solution for 2025 SSD CTF - Dirty VM and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

python

## Phases

### analysis: Write Up

Dirty VM 문제는 prob, opcode가 제공된다. prob은 실행되면서 먼저 opcode를 읽어 opcode 배열에 그래도 로드하고, 사용자가 넘긴 .ssd 파일의 매직 넘버 "SSD"를 확인한 뒤 매직 넘버 뒤의 문자열을 메모리에 적재한다. 파일의 매직 넘버가 검증되면 run_vm() 함수가 호출되어 opcode를 실행하기 시작한다. VM은 0x12를 만나면 종료하는데, 종료 직전에 run_vm 내부의 데이터 배열이 암호화된 플래그 값과 일치해야 "correct!"가 출력된다. opcode를 분석해 보면 초기화 구간에서 R0을 0으로 만들고 R1에 0x20, R2에 0x41, R3에 0x2A를 각각 넣은 뒤, R0이 0x20에 도달할 때까지 루프를 돌며 flag[R0]에 0x41을 더한 뒤 해당 값에 0x2A를 xor하는 연산을 진행한다. 즉, 정리하자면 따라서 복호화는

```python
enc = (orig + 0x41) ^ 0x2A
```

### analysis: Write Up (command 2)

Dirty VM 문제는 prob, opcode가 제공된다. prob은 실행되면서 먼저 opcode를 읽어 opcode 배열에 그래도 로드하고, 사용자가 넘긴 .ssd 파일의 매직 넘버 "SSD"를 확인한 뒤 매직 넘버 뒤의 문자열을 메모리에 적재한다. 파일의 매직 넘버가 검증되면 run_vm() 함수가 호출되어 opcode를 실행하기 시작한다. VM은 0x12를 만나면 종료하는데, 종료 직전에 run_vm 내부의 데이터 배열이 암호화된 플래그 값과 일치해야 "correct!"가 출력된다. opcode를 분석해 보면 초기화 구간에서 R0을 0으로 만들고 R1에 0x20, R2에 0x41, R3에 0x2A를 각각 넣은 뒤, R0이 0x20에 도달할 때까지 루프를 돌며 flag[R0]에 0x41을 더한 뒤 해당 값에 0x2A를 xor하는 연산을 진행한다. 즉, 정리하자면 따라서 복호화는

```python
dec = (enc ^ 0x2A) - 0x41
```

### analysis: Write Up (command 3)

Dirty VM 문제는 prob, opcode가 제공된다. prob은 실행되면서 먼저 opcode를 읽어 opcode 배열에 그래도 로드하고, 사용자가 넘긴 .ssd 파일의 매직 넘버 "SSD"를 확인한 뒤 매직 넘버 뒤의 문자열을 메모리에 적재한다. 파일의 매직 넘버가 검증되면 run_vm() 함수가 호출되어 opcode를 실행하기 시작한다. VM은 0x12를 만나면 종료하는데, 종료 직전에 run_vm 내부의 데이터 배열이 암호화된 플래그 값과 일치해야 "correct!"가 출력된다. opcode를 분석해 보면 초기화 구간에서 R0을 0으로 만들고 R1에 0x20, R2에 0x41, R3에 0x2A를 각각 넣은 뒤, R0이 0x20에 도달할 때까지 루프를 돌며 flag[R0]에 0x41을 더한 뒤 해당 값에 0x2A를 xor하는 연산을 진행한다. 즉, 정리하자면 따라서 복호화는

```python
enc = "bebeaf96b25e878e5b848c8a598abda48aae838887878c85828c8a595b595c94"
dec = list(((int(enc[i:i+2], 16) ^ 0x2A) - 0x41) & 0xFF for i in range(0, len(enc), 2))
print(''.join(chr(i) for i in dec))
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `REV/Dirty_VM/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/Dirty_VM/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
