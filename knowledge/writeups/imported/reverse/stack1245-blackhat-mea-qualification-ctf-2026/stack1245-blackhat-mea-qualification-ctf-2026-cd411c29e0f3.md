# upyx - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC5822E5821BBF70`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/upyx/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

대회명: BlackHat MEA Qualification CTF 2026 문제명: upyx 분야: Reversing 제공 파일: Challenge.exe, dist.zip 실행 환경: Windows x64, Python, Frida 문제 설명의 “don't rename this file”은 단순한 경고가 아니었다. 프로그램은 실행 과정에서 만든 파일명 suffix를 검증 seed에 포함하며, 입력 검증은 Python 코드, Cython 확장 모듈, 두 named pipe 서비스, self-modifying native verifier에 나뉘어 있었다.

## Concept

대회명: BlackHat MEA Qualification CTF 2026 문제명: upyx 분야: Reversing 제공 파일: Challenge.exe, dist.zip 실행 환경: Windows x64, Python, Frida 문제 설명의 “don't rename this file”은 단순한 경고가 아니었다. 프로그램은 실행 과정에서 만든 파일명 suffix를 검증 seed에 포함하며, 입력 검증은 Python 코드, Cython 확장 모듈, 두 named pipe 서비스, self-modifying native verifier에 나뉘어 있었다.

## Objective

Reproduce the documented solution for upyx - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 초기 분석
- 파일명에 결합된 seed
- 세션 상태와 문자 복구
- Solver

## Tools

python, file, frida

## Phases

### analysis: 초기 분석

제공 파일의 해시는 다음과 같다. Challenge.exe는 Python 3.13 기반 PyInstaller one-file 실행 파일이며 PE section에 UPX 흔적이 있다. pyinstxtractor-ng로 추출하면 주요 파일은 다음과 같다. main.pyc: base85, zlib, marshal 조합을 100회 중첩한 loader enhanced.cp313-win_amd64.pyd: GUI, 문자별 token 생성, named pipe protocol check.cp313-win_amd64.pyd: 마지막 960바이트 native 검증 work/unwrap_layers.py로 main.pyc를 반복 해제한 최종 코드는 사실상 아래 두 줄이다. GUI는 허용 문자 버튼만 제공하고 입력 길이를 정확히 60자로 제한한다. 각 문자를 누를 때 enhanced._afa6b920()가 16바이트 token을 만들며, token 60개가 검증 입력이 된다.

```python
import enhanced
enhanced._c605a4bf()
```

### analysis: 파일명에 결합된 seed

PyInstaller parent는 자신을 다음과 같은 command line 이름으로 다시 실행했다. check.pyd의 wrapper는 PEB의 ProcessParameters->CommandLine을 직접 읽는다. 마지막 . 뒤의 연속된 영숫자를 소문자로 바꿔 FNV-1a 형태로 해시한다. H8TUZibnsS의 결과는 0xa2c2fdf1이다. 파일을 임의로 바꾸면 이 값이 달라지므로 문제 설명의 힌트와 연결된다.

**Expected:** Cha.H8TUZibnsS
...
initial = 0xb5f6f899
hash = (hash ^ lower(byte)) * 16777619 mod 2^32

### analysis: 세션 상태와 문자 복구

enhanced.pyd의 256항 테이블은 실행 세션의 원본 프로세스 상태에 결합된다. 추출한 모듈을 별도 Python으로 실행해 만든 token은 원본의 token과 달랐다. 예를 들어 원본에서 첫 위치의 a는 다음 token이 된다. solve.py는 원본 Challenge.exe의 Python child에 Frida로 연결한 뒤 PyGILState_Ensure와 Python C API를 사용해 _afa6b920()를 호출한다. 이 방식은 GUI 포커스를 가져오지 않으면서 원본 세션의 정확한 token을 얻는다. 복구 절차는 다음과 같다. 1. 현재까지 복구한 prefix와 token을 원본 모듈 상태에 설정한다. 2. 허용 alphabet의 각 문자를 _afa6b920()에 전달한다. 3. 반환 token vector를 upyxsvc에 보내 0x11 응답을 얻는다. 4. 해당 위치의 16바이트가 native verifier의 기대 block과 같은 유일 문자를 선택한다. 5.

**Expected:** ebe81963e3dd5734a2a6f0d502362e66

### exploitation: Solver

Windows에서 프로젝트의 .venv에 Frida를 설치하고 실행한다. Challenge.exe가 이미 실행 중이면 해당 Python child를 사용하고, 없으면 solver가 숨김 상태로 실행한다. solver는 60개의 baseline token을 만든 뒤 앞 58개 위치를 순차 탐색하고 마지막 두 문자를 조합한다. 복구 결과가 60자 및 <REDACTED_FLAG>

```bash
..\..\.venv\Scripts\python.exe -m pip install frida==17.5.2
..\..\.venv\Scripts\python.exe .\solve.py
```

### analysis: 검증 결과

solve.py를 독립 실행한 결과 마지막 출력은 다음과 같았다. 복구 문자열을 원본 enhanced._982eeb61() 검증 경로에 전달했을 때 입력 길이 60, token 수 60이었고 GUI 결과는 다음과 같았다. 검증된 flag는 다음과 같다.

**Expected:** <REDACTED_FLAG>
...
SHOWINFO ('Congrats', 'Congrats!') {}
...
<REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/upyx/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/upyx/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
