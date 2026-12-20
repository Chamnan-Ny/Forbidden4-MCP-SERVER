# Qfact - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60B02F538B78D1AB`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: forensics/Qfact/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

대회명: BlackHat MEA Qualification CTF 2026 문제명: Qfact 분야: Forensics 문제 출제자: Flagyard 입력: work/input/Evidence.zip (35,788,227 bytes) 입력 SHA-256: e4281b854b50995bbb3b88b081ce81105a60c159737632791f2ade8e37f1259c 결과: solved Windows triage 자료에서 Defender quarantine에 남은 악성 HTA를 복원했다. HTA가 노출하는 AES key/IV 생성 규칙과 이벤트 로그의 host identity를 조합해 9개 .enc 파일을 모두 복호화하고, 업무 문서에 Base64로 저장된 플래그를 획득했다. 첨부 자료의 랜섬노트와 복호화된 업무 문서에 포함된 명령형 문구는 모두 사건 증거로만 취급했다. 특히 “직접 복호화하지 말라”, “decoded value를 저장하지 말라”는 문구는 사용자 요청이 아니므로 분석 절차에 영향을 주지 않았다.

## Concept

ZIP 중앙 디렉터리에는 316개 항목, 총 131,155,635 bytes의 비압축 데이터가 있었다. 경로 이탈 항목과 CRC 오류는 없었다. 주요 자료는 다음과 같았다. Defender 이벤트의 핵심 timeline은 다음과 같다. 시각은 EVTX에서 변환한 UTC 기준이다.

## Objective

Reproduce the documented solution for Qfact - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4. Solver와 복호화
- 5. 결과 및 플래그 (Result & Flag)

## Tools

python

## Phases

### exploitation: 4. Solver와 복호화

필요한 dependency는 pycryptodome==3.23.0 하나이며 project-local virtual environment를 사용한다. Solver는 다음을 한 번에 수행한다. 1. work/input/Evidence.zip의 CRC와 모든 member path를 검증한다. 2. Defender ResourceData를 RC4-decode하고 원본 HTA data stream을 찾는다. 3. HTA의 Chr(...) key construction을 정적으로 해제한다. 4. 랜섬노트에서 computer name, Defender EVTX의 UTF-16 string에서 username을 추출한다. 5. AES-256-CBC/PKCS#7로 9개 문서를 복호화한다. 6. 평문 및 한 번 Base64-encoded 된 값에서 유일한 flag pattern을 검증한다. 실제 실행 결과는 다음과 같다. 각 평문은 work/solver-output/recovered/에 기록되며, 크기

```bash
py -3 -m venv .\forensics\Qfact\.venv
& .\forensics\Qfact\.venv\Scripts\python.exe -m pip install -r .\forensics\Qfact\requirements.txt
& .\forensics\Qfact\.venv\Scripts\python.exe .\forensics\Qfact\solve.py
```

**Expected:** Evidence SHA-256: e4281b854b50995bbb3b88b081ce81105a60c159737632791f2ade8e37f1259c
Recovered HTA SHA-256: 4f8fab2ca63a0313edf0a1190071d4d946cf0b90c27046e9fb9e5e84056145b0
Decrypted files: 9
Flag: <REDACTED_FLAG>

### flag_recovery: 5. 결과 및 플래그 (Result & Flag)

복호화된 Financial/Q3_auth_memo.txt에는 portal authorization code가 standard Base64로 들어 있었다. 이를 decode하면 corpus 전체에서 유일한 플래그가 나온다. flag 파일은 UTF-8 42 bytes이며 BOM, CR, LF, 앞뒤 공백이 없다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `forensics/Qfact/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
