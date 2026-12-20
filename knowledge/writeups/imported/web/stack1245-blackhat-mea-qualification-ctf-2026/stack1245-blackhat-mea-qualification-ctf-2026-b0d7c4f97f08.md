# Huddle - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-936BC845A0A004C6`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Huddle/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

대회명: BlackHat MEA Qualification CTF 2026 문제명: Huddle 분야: web 접속 정보: vm.json의 HTTP endpoint 결과: solved Huddle은 가입 사용자를 기본 member로 만들고, 서명된 초대 링크를 통해 역할을 갱신한다. owner만 video_messages를 켜고 업로드 파일의 thumbnail을 생성할 수 있다. 풀이 체인은 취약한 초대 MAC을 이용한 owner 승격과 FFmpeg QuickTime external data reference를 이용한 /flag.txt 읽기 두 단계다.

## Concept

대회명: BlackHat MEA Qualification CTF 2026 문제명: Huddle 분야: web 접속 정보: vm.json의 HTTP endpoint 결과: solved Huddle은 가입 사용자를 기본 member로 만들고, 서명된 초대 링크를 통해 역할을 갱신한다. owner만 video_messages를 켜고 업로드 파일의 thumbnail을 생성할 수 있다. 풀이 체인은 취약한 초대 MAC을 이용한 owner 승격과 FFmpeg QuickTime external data reference를 이용한 /flag.txt 읽기 두 단계다.

## Objective

Reproduce the documented solution for Huddle - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 초기 분석
- 1. SHA-256 prefix-MAC 길이 확장으로 owner 승격
- Exploit
- 검증 결과

## Tools

python

## Phases

### analysis: 초기 분석

제공된 문제 이미지는 SHA-256 0417824298dc84a6264a9585beb3e45d36273fe02b15f306f2857e8208f60cde이며, 문제명과 다음 흐름을 제시했다. 1. 일반 member로 시작한다. 2. workspace owner 권한을 얻는다. 3. owner-only 추가 기능을 서버를 보는 창으로 이용한다. 루트 페이지는 React SPA이고 /bundle.js의 SHA-256은 a58d8db595d5122b11d4c8fe20d0530d3c0c152a40766ac04de2508e59a71574였다. bundle에서 확인한 주요 API는 다음과 같다. 정상 가입 후 /api/me는 role: member를 반환했고, member가 settings를 변경하면 403 {"error":"owner only"}였다. 초대 응답의 token을 Base64 decode하면 다음 형식이었다. sig는 64자리 SHA-256 계열 hex 문자열이었다.

**Expected:** team=main&email=&role=member

### analysis: 1. SHA-256 prefix-MAC 길이 확장으로 owner 승격

단순히 payload의 role=member를 role=owner로 바꾸고 기존 서명을 재사용하면 403 invalid invite signature가 발생했다. register/join JSON에 별도 role 필드를 넣는 mass assignment도 역할을 바꾸지 못했다. 반면 알려진 서명과 원문에 SHA-256 Merkle-Damgård padding 및 &role=owner를 붙이는 length-extension을 적용하고, 가정한 secret 길이를 1부터 64까지 검사했을 때 길이 12에서 서버가 초대를 승인했다. 위조된 decode payload의 구조는 다음과 같다. 서버 응답과 /api/me가 모두 role: owner를 반환했다. 이 결과로부터 초대 MAC이 HMAC이 아니라 SHA256(secret || payload) 형태이고 secret 길이가 12바이트임을 확인했다. 파서는 마지막 role을 채택하므로 추가한 owner가 적용된다.

**Expected:** team=main&email=&role=member || SHA256-padding || &role=owner

### exploitation: Exploit

solve.py는 중간 파일이나 기존 세션 없이 다음을 모두 수행한다. 1. 무작위 일회용 member 계정을 가입한다. 2. 초대 payload와 signature를 받아 secret 길이 1..64의 SHA-256 length extension을 시도한다. 3. 길이 12에서 owner 승격을 확인한다. 4. video_messages를 활성화한다. 5. /flag.txt를 external alis dref로 가리키고 custom palette를 포함하는 MOV를 메모리에서 만든다. 6. 업로드 및 thumbnail 생성을 요청한다. 7. JPEG 픽셀을 nearest codeword로 복호화하고 flag 형식을 검증한다. 필요한 Python 패키지는 requests와 Pillow다. 프로젝트 로컬 .venv에서 다음과 같이 실행한다. 실패하면 nonzero로 종료하며, 계정 password와 session cookie는 메모리에만 둔다.

```bash
.\.venv\Scripts\python.exe -m pip install requests Pillow
.\.venv\Scripts\python.exe "web\Huddle\solve.py"
```

### analysis: 검증 결과

solve.py를 독립적으로 두 번 실행한 결과는 다음과 같았다. 검증된 flag는 다음과 같다.

**Expected:** [+] owner escalation accepted with secret length 12
[+] thumbnail file_id=F00000033 url=/thumbnails/2cb91fb62be7c32b.jpg
[+] palette decode maximum JPEG error=2
<REDACTED_FLAG>
...
[+] owner escalation accepted with secret length 12
[+] thumbnail file_id=F00000034 url=/thumbnails/929b5ee18e46b387.jpg
[+] palette decode maximum JPEG error=2
<REDACTED_FLAG>
...
<REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Huddle/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
