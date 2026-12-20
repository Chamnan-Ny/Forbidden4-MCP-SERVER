# ROOTCTF - WEBHACKING – Phishing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E1C4D739ED00A0D`
> Repository: junhoyeo/WriteUps
> Original path: CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#welcome50
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

결국 SQL injection 뿐인가… 여러가지 방법들을 사용해 봤지만 리디렉션은 되지 않았다..

## Concept

결국 SQL injection 뿐인가… 여러가지 방법들을 사용해 봤지만 리디렉션은 되지 않았다..

## Objective

Apply the documented 역시 FLAG IS IN HERE만 나올 뿐… 실패닷! technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- 제 회 서울디지텍고등학교 해킹방어대회
- Welcome(50)
- 누가 내 패스워드좀 알려줘
- MISC – Calculate(167)
- 플래그가 적힌 친구의 단어장을 잃어버렸다
- MISC – Vocabulary
- 인내의 시간
- REVERSING – Stage Game(229)
- 로그인 페이지인데 로그인이 안된다
- WEBHACKING – Login
- 결국 SQL injection 뿐인가… 여러가지 방법들을 사용해 봤지만 리디렉션은 되지 않았다..
- 역시 FLAG IS IN HERE만 나올 뿐… 실패닷!
- 년 라는 회사가 화성에 진출했다
- WEBHACKING – SPACE PROSPECTION
- 주어진 링크를 클릭하면 부적절한 접근이라는 알림이 표시되면서 이전 페이지로 리디렉션된다.
- WEBHACKING – Phishing

## Tools

python, file

## Phases

### analysis: Recognize WEBHACKING – Phishing

주어진 링크를 클릭하면 부적절한 접근이라는 알림이 표시되면서 이전 페이지로 리디렉션된다.

### exploitation: WEBHACKING – Phishing

Apply the documented webhacking – phishing technique with challenge-specific parameters and inspect the result.

**Expected:** 1.
var
b = 200;
2.
for
(a = 0; a <= 20; a++) {
3.
b = b + ((a * b) - (a / b));
4.
if
(a == 0) b = 70;
5.
else
if
(a == 1) b = 76;
6.
else
if
(a == 3) b = 71;
7.
else
if
(a == 2) b = 65;
8.
else
if
(a == 4) b = 123;
9.
else
if
(a == 20) b = 125;
10.
else
if
(a == 5) {
11.
continue
12.
}
else
if
(a == 6) {

### analysis: WEBHACKING – Phishing (implementation 2)

Apply the documented webhacking – phishing technique with challenge-specific parameters and inspect the result.

**Expected:** 13.
alert(
"
"
);
14.
continue
15.
}
else
if
(a == 7) {

### analysis: WEBHACKING – Phishing (implementation 3)

Apply the documented webhacking – phishing technique with challenge-specific parameters and inspect the result.

**Expected:** 16.
alert(
"
"
);
17.
continue
18.
}
else
if
(a == 8) {

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#welcome50
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#misc-calculate167
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#misc-vocabulary
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#reversing-stage-game229
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#webhacking-login
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#역시-flag-is-in-here만-나올-뿐-실패닷
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#webhacking-space-prospection
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2017/ROOTCTF/ROOTCTF_1_WriteUP_JunhoYeo.pdf#webhacking-phishing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
