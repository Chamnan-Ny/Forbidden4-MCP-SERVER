# collision exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-623A54DAB1DF7CA4`
> Repository: junhoyeo/WriteUps
> Original path: pwnable.kr/002. collision/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/002.%20collision/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for collision exploit.

## Concept

Reproduce the documented solution for collision exploit and recover the flag.

## Objective

Reproduce the documented solution for collision exploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ⚙ junhoyeo@Macbookui-MacBook-Pro  ~/Documents/pwnable.kr/2. collision   master  python3 exploit.py3
[+] Connecting to pwnable.kr on port 2222: Done
[+] Downloading './col.c' to 'col.c': Found b'/home/col/col.c' in ssh cache
[*] hashcode : 568134124
[+] Opening new channel: './col `python -c \'print "\\xc8\\xce\\xc5\\x06"*4 + "\\xcc\\xce\\xc5\\x06"\'`': Done
[+] Recieving all data: Done (52B)
[*] Closed SSH channel with pwnable.kr
daddy! I just managed to create a hash collision :)

[*] FLAG : daddy! I just managed to create a hash collision :)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ⚙ junhoyeo@Macbookui-MacBook-Pro  ~/Documents/pwnable.kr/2. collision   master ●  python2 exploit.py2
[+] Connecting to pwnable.kr on port 2222: Done
[!] Couldn't check security settings on 'pwnable.kr'
[+] Downloading './col.c' to 'col.c': Found '/home/col/col.c' in ssh cache
[*] hashcode : 568134124
[+] Opening new channel: './col \xc8\xce\xc5\x06\xc8\xce\xc5\x06\xc8\xce\xc5\x06\xc8\xce\xc5\x06\xcc\xce\xc5\x06': Done
[+] Receiving all data: Done (52B)
[*] Closed SSH channel with pwnable.kr
daddy! I just managed to create a hash collision :)

[*] FLAG : daddy! I just managed to create a hash collision :)

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `pwnable.kr/002. collision/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/002.%20collision/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
