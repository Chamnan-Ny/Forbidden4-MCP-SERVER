# week 02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2EFE51976D04C61`
> Repository: junhoyeo/WriteUps
> Original path: forensics/week-02/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/forensics/week-02/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

pcapfix로 먼저 봤는데 문제가 없었다. .pcapng 확장자를 주니 와이어샤크로 열렸고, HTTP 통신으로 받은 오브젝트를 추출할 수 있었다.

## Concept

pcapfix로 먼저 봤는데 문제가 없었다. .pcapng 확장자를 주니 와이어샤크로 열렸고, HTTP 통신으로 받은 오브젝트를 추출할 수 있었다.

## Objective

Reproduce the documented solution for week 02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- #2. [Network Recovery! (xcz.kr-prob13)](http://xcz.kr/START/prob/prob13.php)
- #2. [Network Recovery! (xcz.kr-prob13)](http://xcz.kr/START/prob/prob13.php) (command 2)

## Tools

file

## Phases

### exploitation: #2. [Network Recovery! (xcz.kr-prob13)](http://xcz.kr/START/prob/prob13.php)

pcapfix로 먼저 봤는데 문제가 없었다. .pcapng 확장자를 주니 와이어샤크로 열렸고, HTTP 통신으로 받은 오브젝트를 추출할 수 있었다.

```bash
ls
%2f         favicon.ico index.html  treasure1   treasure2   treasure3
file treasure1
treasure1: PNG image data, 700 x 350, 8-bit/color RGB, non-interlaced
file treasure2
treasure2: data
file treasure3
treasure3: data
cat treasure1 treasure2 treasure3 > treasure.png
```

**Expected:** [*] Your pcap file looks proper. Nothing to fix!

### exploitation: #2. [Network Recovery! (xcz.kr-prob13)](http://xcz.kr/START/prob/prob13.php) (command 2)

pcapfix로 먼저 봤는데 문제가 없었다. .pcapng 확장자를 주니 와이어샤크로 열렸고, HTTP 통신으로 받은 오브젝트를 추출할 수 있었다.

```py
>>> hashlib.md5('NET₩oRK1sFun'.encode('utf-8')).hexdigest()
'a7aa98416c3701ec5db2f31014cda375' # Wrong
>>> hashlib.md5('NET\oRK1sFun'.encode('utf-8')).hexdigest()
'2f4a11572d9ff67baebdb2f3899d7a84' # Correct
```

**Expected:** [*] Your pcap file looks proper. Nothing to fix!

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `forensics/week-02/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/forensics/week-02/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
