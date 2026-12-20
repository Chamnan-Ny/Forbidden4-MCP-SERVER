# hah got em

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B042D4549E182D54`
> Repository: downunderctf/Challenges_2024_Public
> Original path: web/hah-got-em/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/web/hah-got-em/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

hah got em ============ Goal for the challenge is to read /etc/flag.txt from the instance. The challenge just pulls gotenberg version 8.0.3 and copies the flag in. Checking the version releases for gotenberg, there following version (8.1.0) was a security update, but there is no public PoC. Diffing v8.1.0 with v8.0.3 we can see that a new test case was added for file read. Alternatively, this regex was insecure and you could bypass using /proc/self/root. The index.html shows both solutions and solve.sh executes a curl command to convert the HTML to PDF.

## Concept

hah got em ============ Goal for the challenge is to read /etc/flag.txt from the instance. The challenge just pulls gotenberg version 8.0.3 and copies the flag in. Checking the version releases for gotenberg, there following version (8.1.0) was a security update, but there is no public PoC. Diffing v8.1.0 with v8.0.3 we can see that a new test case was added for file read. Alternatively, this regex was insecure and you could bypass using /proc/self/root. The index.html shows both solutions and solve.sh executes a curl command to convert the HTML to PDF.

## Objective

Reproduce the documented solution for hah got em and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
FROM gotenberg/gotenberg:8.0.3

COPY flag.txt /etc/flag.txt

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

    /etc/passwd
    

    \\localhost/etc/passwd

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `web/hah-got-em/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/web/hah-got-em/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
