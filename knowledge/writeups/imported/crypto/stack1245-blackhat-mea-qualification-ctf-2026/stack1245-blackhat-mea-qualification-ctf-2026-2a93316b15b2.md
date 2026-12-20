# Popcnt Oracle - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E64897B720FDD402`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Popcnt Oracle/analysis/original-write-up.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/analysis/original-write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

문제명: Popcnt Oracle 분야: Crypto 접속 정보: tcp.flagyard.com:29212 제공 파일: popcnt_oracle.tar.gz.zip 서버는 무작위 plaintext m을 textbook RSA로 암호화한 c를 공개한다. 사용자가 보낸 ciphertext x에 대해 서버는 x^d mod n의 Hamming weight를 반환한다. RSA의 곱셈 성질로 2^{-i}m mod n의 parity를 복구한 뒤 m을 재구성했다. 제공 파일의 SHA-256은 다음과 같다.

## Concept

서버는 padding이 없는 RSA와 반복 가능한 decryption side channel을 함께 제공한다. 공개 지수 e를 알면 원하는 정수 a에 대해 다음 ciphertext를 만들 수 있다. \[ C_a = c \cdot a^e \bmod n \] 서버가 이를 복호화하면 a m mod n을 얻는다. \[ C_a^d \equiv m a \pmod n \] 따라서 오라클 출력은 HW(am mod n)이다.

## Objective

Reproduce the documented solution for Popcnt Oracle - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. 초기 분석 (Initial Analysis)
- 모호한 비트 해소
- 4. 익스플로잇 (Exploit)
- 4. 익스플로잇 (Exploit) (command 2)

## Tools

python

## Phases

### analysis: 2. 초기 분석 (Initial Analysis)

prob.py는 1024비트 소수 두 개로 RSA modulus를 만들고 다음 값을 출력한다. 서버는 연결할 때마다 m, p, q를 새로 생성한다. 공격과 최종 제출을 한 TCP 세션에서 끝내야 한다.

```python
m = secrets.randbelow(n)
c = pow(m, e, n)

print(f"{e = }")
print(f"{n = }")
print(f"{c = }")
while True:
    x = int(input("x> "))
    if x == m:
        print(flag)
        break
    print(pow(x, d, n).bit_count())
```

### analysis: 모호한 비트 해소

같은 과정을 z=3m mod n에 적용한다. q=floor(3m/n)이고 q는 0, 1, 2 중 하나다. \[ u_z \equiv -z n^{-1} \equiv 3u+q \pmod R \] 3u+q의 관측 비트를 이용하면 binary carry를 낮은 비트부터 계산할 수 있다. solver는 세 가지 q를 시도하고 모호한 u 비트만 분기한다. 마지막에 다음 조건으로 후보를 검증한다.

```python
0 <= m < n
(3 * m) // n == q
pow(m, e, n) == c
```

### exploitation: 4. 익스플로잇 (Exploit)

전체 solver는 같은 디렉터리의 solve.py다. Python 표준 라이브러리만 사용한다. 다음 명령은 로컬 수학 검증을 실행한다. 확인한 출력은 다음과 같다. 원격 공격은 다음 명령으로 실행했다. solver는 c * Enc(2^-1)^i mod n을 연속 생성한다. 먼저 원래 값의 Hamming weight를 조회하고, weight가 유지된 전이에 대해서만 -x mod n을 추가로 조회한다. 이 방식은 보수 쿼리 수를 줄인다. 원격 실행 결과는 다음과 같다. work/evidence.json에는 해당 세션의 n, c, 복구한 m, 모호한 비트 위치, 보조 관측값과 쿼리 수를 저장했다. 공개값만으로 pow(m,e,n)==c를 다시 계산할 수 있다.

```bash
.\.venv\Scripts\python.exe ".\crypto\Popcnt Oracle\solve.py" --self-test --self-test-rounds 20
```

**Expected:** self-test passed: 80 cases
...
[+] n bits: 2047, ambiguous base bits: 29
[+] multiplier 3 unresolved overlaps: 1
[+] recovered plaintext satisfies pow(m, e, n) == c
[+] oracle queries: 3680
<REDACTED_FLAG>

### exploitation: 4. 익스플로잇 (Exploit) (command 2)

전체 solver는 같은 디렉터리의 solve.py다. Python 표준 라이브러리만 사용한다. 다음 명령은 로컬 수학 검증을 실행한다. 확인한 출력은 다음과 같다. 원격 공격은 다음 명령으로 실행했다. solver는 c * Enc(2^-1)^i mod n을 연속 생성한다. 먼저 원래 값의 Hamming weight를 조회하고, weight가 유지된 전이에 대해서만 -x mod n을 추가로 조회한다. 이 방식은 보수 쿼리 수를 줄인다. 원격 실행 결과는 다음과 같다. work/evidence.json에는 해당 세션의 n, c, 복구한 m, 모호한 비트 위치, 보조 관측값과 쿼리 수를 저장했다. 공개값만으로 pow(m,e,n)==c를 다시 계산할 수 있다.

```bash
.\.venv\Scripts\python.exe ".\crypto\Popcnt Oracle\solve.py" `
  --host tcp.flagyard.com `
  --port 29212 `
  --batch-size 256 `
  --timeout 180 `
  --evidence ".\crypto\Popcnt Oracle\work\evidence.json"
```

**Expected:** self-test passed: 80 cases
...
[+] n bits: 2047, ambiguous base bits: 29
[+] multiplier 3 unresolved overlaps: 1
[+] recovered plaintext satisfies pow(m, e, n) == c
[+] oracle queries: 3680
<REDACTED_FLAG>

### flag_recovery: 5. 결과 및 플래그 (Result & Flag)

서버에 복구한 m을 제출해 다음 flag를 받았다.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Popcnt Oracle/analysis/original-write-up.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/analysis/original-write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
