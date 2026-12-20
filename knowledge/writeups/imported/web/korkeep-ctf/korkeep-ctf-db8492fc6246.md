# command injection 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E823A0AEE4DB7380`
> Repository: korkeep/CTF
> Original path: level1/command-injection-1/README.md
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/command-injection-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** CTF
**Difficulty:** 

## Description

문제 URL: https://dreamhack.io/wargame/challenges/44 특정 Host에 ping 패킷을 보내는 서비스입니다. Command Injection을 통해 플래그를 획득하세요. 플래그는 flag.py에 있습니다.

## Concept

문제 URL: https://dreamhack.io/wargame/challenges/44 특정 Host에 ping 패킷을 보내는 서비스입니다. Command Injection을 통해 플래그를 획득하세요. 플래그는 flag.py에 있습니다.

## Objective

Reproduce the documented solution for command injection 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Phases

### exploitation: Solve

1. 먼저 1.1.1.1로 테스트 2. 개발자모드에서 입력칸에 아래와 같은 내용 확인 3. 다음과 같이 수정 4. 입력칸에 명령어 추가하여 입력 5. flag.py 내용을 확인하여 플래그 획득

```bash
PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.390 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.561 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.232 ms
```

**Expected:** PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.390 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.561 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.232 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 1.232/1.394/1.561 ms
total 32
drwxr-xr-x    1 dreamhac dreamhac      4096 Feb 22 02:57 .
dr-xr-xr-x    1 root     root          4096 Feb 22 02:57 ..
drwxr-xr-x    2 dreamhac dreamhac      4096 Feb 22 02:57 __pycache__
-rwxr-xr-x    1 root     root           955 May  7  2024 app.py
-rw-r--r--    1 root     root            36 May  7  2024 flag.py
-rwxr-xr-x    1 root     root             5 May  7  2024 requirements.txt
drwxr-xr-x    5 root     root          4096 May  7  2024 static
drwxr-xr-x    2 root     root          4096 May  7  2024 templates
...
PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.306 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.639 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.314 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip mi

### exploitation: Solve (command 2)

1. 먼저 1.1.1.1로 테스트 2. 개발자모드에서 입력칸에 아래와 같은 내용 확인 3. 다음과 같이 수정 4. 입력칸에 명령어 추가하여 입력 5. flag.py 내용을 확인하여 플래그 획득

Documented artifact:

**Expected:** PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.390 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.561 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.232 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 1.232/1.394/1.561 ms
total 32
drwxr-xr-x    1 dreamhac dreamhac      4096 Feb 22 02:57 .
dr-xr-xr-x    1 root     root          4096 Feb 22 02:57 ..
drwxr-xr-x    2 dreamhac dreamhac      4096 Feb 22 02:57 __pycache__
-rwxr-xr-x    1 root     root           955 May  7  2024 app.py
-rw-r--r--    1 root     root            36 May  7  2024 flag.py
-rwxr-xr-x    1 root     root             5 May  7  2024 requirements.txt
drwxr-xr-x    5 root     root          4096 May  7  2024 static
drwxr-xr-x    2 root     root          4096 May  7  2024 templates
...
PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.306 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.639 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.314 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip mi

### exploitation: Solve (command 3)

1. 먼저 1.1.1.1로 테스트 2. 개발자모드에서 입력칸에 아래와 같은 내용 확인 3. 다음과 같이 수정 4. 입력칸에 명령어 추가하여 입력 5. flag.py 내용을 확인하여 플래그 획득

Documented artifact:

**Expected:** PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.390 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.561 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.232 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 1.232/1.394/1.561 ms
total 32
drwxr-xr-x    1 dreamhac dreamhac      4096 Feb 22 02:57 .
dr-xr-xr-x    1 root     root          4096 Feb 22 02:57 ..
drwxr-xr-x    2 dreamhac dreamhac      4096 Feb 22 02:57 __pycache__
-rwxr-xr-x    1 root     root           955 May  7  2024 app.py
-rw-r--r--    1 root     root            36 May  7  2024 flag.py
-rwxr-xr-x    1 root     root             5 May  7  2024 requirements.txt
drwxr-xr-x    5 root     root          4096 May  7  2024 static
drwxr-xr-x    2 root     root          4096 May  7  2024 templates
...
PING {target_ip} ({target_ip}): 56 data bytes
64 bytes from {target_ip}: seq=0 ttl=42 time=1.306 ms
64 bytes from {target_ip}: seq=1 ttl=42 time=1.639 ms
64 bytes from {target_ip}: seq=2 ttl=42 time=1.314 ms

--- {target_ip} ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip mi

## Source

- Repository: `korkeep/CTF`
- Path: `level1/command-injection-1/README.md`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/command-injection-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
