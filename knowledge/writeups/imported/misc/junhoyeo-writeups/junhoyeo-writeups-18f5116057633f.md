# DIMICTF 본선 - 프라푸치노 (1st, 1609) - image

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82977974D32139D1`
> Repository: junhoyeo/WriteUps
> Original path: CTF-2018/DIMICTF-finals/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md#maaaath
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

누구나 password를 설정해서 파일을 업로드할 수 있음 숨겨져 있는 어드민 페이지에 가면 storage의 파일 리스트를 볼 수 있음 FLAG의 게시물 id는 00000000000000000000000000000000

## Concept

누구나 password를 설정해서 파일을 업로드할 수 있음 숨겨져 있는 어드민 페이지에 가면 storage의 파일 리스트를 볼 수 있음 FLAG의 게시물 id는 00000000000000000000000000000000

## Objective

Apply the documented DIMI STORAGE technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- pwntools로 슥삭했다. Question에서 수학식만 파싱해서 eval()로 계산 결과를 구한 뒤 보내는 방식으로 풀었다.
- MAAAATH
- IDA로 살펴보면 121.170.91.11의 7788 포트에서 값을 읽음을 알 수 있다.
- Waiting
- 누구나 password를 설정해서 파일을 업로드할 수 있음 숨겨져 있는 어드민 페이지에 가면 storage의 파일 리스트를 볼 수 있음 FLAG의 게시물 id는 00000000000000000000000000000000
- DIMI STORAGE
- 힌트가 each pixel이였다. 각각의 픽셀에 대해서 RGB값 구해서 순서대로 이어붙여서 바이너리 파일로 저장하면 ELF 파일이 나온다. 리눅스 시스템에서 실행하면 바로 Flag가 나온다.
- image

## Tools

python, file, curl

## Phases

### analysis: Recognize image

힌트가 each pixel이였다. 각각의 픽셀에 대해서 RGB값 구해서 순서대로 이어붙여서 바이너리 파일로 저장하면 ELF 파일이 나온다. 리눅스 시스템에서 실행하면 바로 Flag가 나온다.

### exploitation: image

Apply the documented image technique with challenge-specific parameters and inspect the result.

Documented artifact:
root@goorm:/workspace/JunhoYeo# chmod +x prob_data
root@goorm:/workspace/JunhoYeo# file prob_data
prob_data: ELF 64-bit LSB  executable, x86-64, version 1 (GNU/Linux), statically linked, for GNU/Linux 3.2.0, BuildID[sha1]=399d90455fbe2b7c214a7fcfc5eb6058a6961e69, not stripped
root@goorm:/workspace/JunhoYeo# ./prob_data
<REDACTED_FLAG>

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `CTF-2018/DIMICTF-finals/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md#maaaath
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md#waiting
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md#dimi-storage
- Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/CTF-2018/DIMICTF-finals/README.md#image

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
