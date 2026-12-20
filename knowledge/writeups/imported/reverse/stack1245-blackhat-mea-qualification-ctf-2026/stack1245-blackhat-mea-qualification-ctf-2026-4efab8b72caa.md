# free-agentic-tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCC94ABF5602C7A5`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/free-agentic-tool/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

free-agent.exe는 무제한 토큰을 제공하는 도구처럼 보인다. 사용자가 값을 입력하면 프로그램은 API 키 오류를 출력하지만, 내부에서는 시스템 정보를 수집해 외부로 보낸다. 실행 파일에서 진단 ZIP의 키를 찾고 피해 호스트의 식별자를 복구하면 PCAP의 X25519 세션까지 연결할 수 있다. 마지막 Model 요청에는 Base64로 인코딩된 플래그가 들어 있다.

## Concept

free-agent.exe는 무제한 토큰을 제공하는 도구처럼 보인다. 사용자가 값을 입력하면 프로그램은 API 키 오류를 출력하지만, 내부에서는 시스템 정보를 수집해 외부로 보낸다. 실행 파일에서 진단 ZIP의 키를 찾고 피해 호스트의 식별자를 복구하면 PCAP의 X25519 세션까지 연결할 수 있다. 마지막 Model 요청에는 Base64로 인코딩된 플래그가 들어 있다.

## Objective

Reproduce the documented solution for free-agentic-tool and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 환경 정보 및 초기 분석
- 하드코딩된 진단 ZIP 키
- 호스트 정보로 결정되는 X25519 개인 스칼라
- 캡처된 세션과의 연결

## Tools

python, tshark

## Phases

### analysis: 환경 정보 및 초기 분석

제공 파일의 해시는 다음과 같다. GoReSym은 실행 파일의 빌드 정보와 사용자 함수를 복구한다. 함수 이름만으로도 입력 처리 → 진단 자료 수집 → 암호화 → ZIP 생성 → 업로드 흐름을 확인할 수 있다. 문자열 영역에는 다음 주소와 헤더가 남아 있다. 프로그램이 보여 주는 문구는 내부 동작을 숨긴다.

**Expected:** Version:             1.20.5
Arch:                amd64
GoVersion            go1.20.5
Path                 fagent/cmd/free-agent

fagent/internal/diagnostics.Collect
fagent/internal/diagnostics.gather
fagent/internal/diagnostics.sealValue
fagent/internal/diagnostics.writeFieldFiles
fagent/internal/report.tryUpload
fagent/internal/util.ZipAndRemove
fagent/internal/ui.handleSubmission
...
http://not-malicious-website.ctf/upload
Content-Type: application/zip
User-Agent: free-agent/1.0.4
...
Your API key appears to be invalid or has been revoked.
Tip: prompts are processed locally on this machine for your privacy.

### analysis: 하드코딩된 진단 ZIP 키

diagnostics.sealValue는 각 진단 값을 아래 형식으로 저장한다. AES 키는 실행 파일에 그대로 들어 있다. 공격자는 실행 파일과 진단 ZIP을 모두 가지고 있으므로 기밀성이 성립하지 않는다. 각 ZIP 항목의 앞 16바이트를 IV로 떼고 나머지를 AES-256-CBC로 복호화하면 된다.

**Expected:** entry = random_iv[16] || AES-256-CBC(key, PKCS#7(value))
...
6e1ac4f78b33905ed20f77a94cb821e63d9512da607ecf1b48a3590ce42db673

### analysis: 호스트 정보로 결정되는 X25519 개인 스칼라

복호화한 진단 자료에서 다음 값을 얻는다. 짧은 사용자 이름과 호스트 이름을 _로 이어 SHA-256을 계산하면 X25519 개인 스칼라가 나온다. 호스트 이름과 사용자 이름은 비밀값이 아니다. 같은 문자열을 아는 사람은 같은 개인 스칼라를 계산할 수 있다.

```python
private_bytes = hashlib.sha256(
    b"lightlight_DESKTOP-DD6SS6U"
).digest()
```

**Expected:** computer_name = DESKTOP-DD6SS6U
hostname      = DESKTOP-DD6SS6U
username      = DESKTOP-DD6SS6U\lightlight
user_input    = /help
cwd           = C:\Users\lightlight\Downloads
collected_at  = 2026-06-17T13:20:48Z
...
a68c071a078d0011ae5ea9698d2a561d57ddb124f11fd2ff34ab7d1076c140a6

### analysis: 캡처된 세션과의 연결

PCAP에는 {target_ip} -> {target_ip}:50051 방향의 평문 HTTP/2 연결이 있다. 클라이언트는 grpc-go/1.62.1을 사용하며 다음 RPC를 호출한다. Init의 protobuf 필드에서 세션 자료를 읽을 수 있다. 진단 자료로 계산한 개인 스칼라의 X25519 공개키는 캡처된 클라이언트 공개키와 일치한다. 캡처된 서버 공개키로 ECDH를 수행하면 공유 비밀도 재현된다. 분석 자료의 관계는 다음과 같다.

Documented artifact:
flowchart LR
    EXE[free-agent.exe] -->|하드코딩 키| ZIP[debug ZIP]
    ZIP -->|AES-CBC 복호화| ID[lightlight + DESKTOP-DD6SS6U]
    ID -->|SHA-256| SK[X25519 private scalar]
    SK -->|공개키 일치 확인| INIT[PCAP Init]
    INIT -->|server public| SHARED[X25519 shared secret]
    INIT --> FINAL[마지막 Model t7]
    FINAL -->|세션 변환 제거 + Base64| FLAG[Flag]

**Expected:** /free.model/Init
/free.model/Prompt
/free.model/Model
...
X25519-Public(a68c...40a6)
= fcce28708604b98004450d32ea2ab2ffb9e4dc1961cc7257af2f80c8c8b1fa76
...
X25519(private, server_public)
= 14488f97ebdc8e8bad1e48057af735b86dbecbea2c6e7105eb7c38145d1e3072

### analysis: 1. 진단 ZIP 복호화

solve.py는 실행 파일에서 확인한 키를 사용해 ZIP의 모든 항목을 복호화한다. PKCS#7 제거까지 성공한 항목만 사용한다.

```python
iv, ciphertext = encrypted[:16], encrypted[16:]
decryptor = Cipher(
    algorithms.AES(DEBUG_ARCHIVE_KEY), modes.CBC(iv)
).decryptor()
padded = decryptor.update(ciphertext) + decryptor.finalize()
```

### analysis: 2. X25519 키 검증

스크립트는 진단 자료로 개인 스칼라를 계산한 후 캡처의 클라이언트 공개키와 비교한다. 이 검사를 통과해야 다음 단계로 이동한다.

```python
private_bytes = hashlib.sha256(
    f"{username}_{hostname}".encode()
).digest()
private_key = <REDACTED_SECRET>
shared_secret = private_key.exchange(
    X25519PublicKey.from_public_bytes(server_public)
)
```

### analysis: 3. 마지막 `Model` 메시지 추출

Model 요청은 네 개의 length-delimited protobuf 필드를 사용한다. 마지막 토큰 t7의 값은 다음과 같다. 세션 변환을 제거한 98바이트 평문은 패딩 없는 Base64다. ==를 보충해 디코딩하면 <REDACTED_FLAG>

**Expected:** nonce       = 66a714851d0fdb918b85b535
tag         = ae9df7c4e52af71180624426f1c0df53
body length = 98
...
QkhGbGFnWXt3aDR0X3kwdV81RWVfMTVuJ3Rfd2g0dF95MHVfRzN0XzhjYzU2YWQ2ODg5NjRmZDVmNzJmM2M0MTQ5NzFiMWQ2fQ

### analysis: 4. 자동화 코드 실행

전체 코드는 같은 디렉터리의 solve.py에 있다. 스크립트는 tshark에 의존하지 않고 ZIP과 PCAP의 원본 바이트를 파싱한다.

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe solve.py -v dist.zip
```

### analysis: 결과

위 명령의 실제 출력은 다음과 같다. 플래그:

**Expected:** [*] username       = lightlight
[*] computer name  = DESKTOP-DD6SS6U
[*] private scalar = a68c071a078d0011ae5ea9698d2a561d57ddb124f11fd2ff34ab7d1076c140a6
[*] client public  = fcce28708604b98004450d32ea2ab2ffb9e4dc1961cc7257af2f80c8c8b1fa76
[*] session        = f3bbb50728251459
[*] server public  = d26e1248c5c117fc4c3afe949b4a3e79dd2890775e9823161edd03e9c319323a
[*] shared secret  = <REDACTED_SECRET>
[*] final packet   = t7, nonce=66a714851d0fdb918b85b535, tag=ae9df7c4e52af71180624426f1c0df53
[*] raw Base64     = QkhGbGFnWXt3aDR0X3kwdV81RWVfMTVuJ3Rfd2g0dF95MHVfRzN0XzhjYzU2YWQ2ODg5NjRmZDVmNzJmM2M0MTQ5NzFiMWQ2fQ
<REDACTED_FLAG>
...
<REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/free-agentic-tool/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
