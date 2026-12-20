# rich project

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A02A5120B51CD14C`
> Repository: pwning/public-writeup
> Original path: codegate2019/rich_project/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/rich_project/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Codegate 2019
**Difficulty:** 

## Description

We are given a link to a website. One of the first things we do is check for a robots.txt and we find: We download and try to extract top\_secret.zip but it is encrypted. We can see the filenames though: This indicates that there is a master password somewhere which will give us the zip password. But we can also see that it contains html/js/\* which likely is the same contents as the files under js/ on the live server. This allows us to attempt to break the ZIP encryption using a known plaintext attack with bkcrack (https://github.com/kimci86/bkcrack). It is important that when we generate the plaintext zip file containing the unencrypted, compressed ie10-viewport-bug-workaround.js, that its

## Concept

We are given a link to a website. One of the first things we do is check for a robots.txt and we find: We download and try to extract top\_secret.zip but it is encrypted. We can see the filenames though: This indicates that there is a master password somewhere which will give us the zip password. But we can also see that it contains html/js/\* which likely is the same contents as the files under js/ on the live server. This allows us to attempt to break the ZIP encryption using a known plaintext attack with bkcrack (https://github.com/kimci86/bkcrack). It is important that when we generate the plaintext zip file containing the unencrypted, compressed ie10-viewport-bug-workaround.js, that its

## Objective

Reproduce the documented solution for rich project and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rich Project
- Rich Project (command 2)
- Rich Project (command 3)

## Tools

wget, file

## Phases

### analysis: Rich Project

We are given a link to a website. One of the first things we do is check for a robots.txt and we find: We download and try to extract top\_secret.zip but it is encrypted. We can see the filenames though: This indicates that there is a master password somewhere which will give us the zip password. But we can also see that it contains html/js/\* which likely is the same contents as the files under js/ on the live server. This allows us to attempt to break the ZIP encryption using a known plaintext

Documented artifact:
Archive:  top_secret.zip
 Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
--------  ------  ------- ---- ---------- ----- --------  ----
       0  Stored        0   0% 01-26-2019 19:31 00000000  __SECRET__/
     133  Defl:N      112  16% 01-15-2019 15:53 d2af9447  __SECRET__/flag.php
     674  Defl:N      340  50% 01-15-2019 17:29 060ffd05  __SECRET__/pricemaker.php
       0  Stored        0   0% 01-26-2019 19:31 00000000  html/
    1506  Defl:N      720  52% 01-26-2019 19:34 47f09190  html/bbs.php
    1019  Defl:N      526  48% 01-26-2019 19:32 1e4e97d7  html/buy.php
       0  Stored        0   0% 01-26-2019 19:31 00000000  html/css/
  117418  Defl:N    19237  84% 06-12-2018 22:30 3d3550ff  html/css/bootstrap.min.css
    2538  Defl:N      915  64% 01-02-2019 11:26 142a9253  html/css/carousel.css
     767  Defl:N      291  62% 01-02-2019 14:27 46d946c8  html/css/signin.css
     201  Defl:N      128  36% 01-15-2019 16:07 27d027b0  html/dbconn.php

**Expected:** User-agent : *
Disallow: /top_secret.zip
Disallow: /
...
$ src/bkcrack -C top_secret.zip -c __SECRET__/flag.php -k c9a99496 d9c6d6fe 75590659 -d flag.php
[17:56:45] Keys
c9a99496 d9c6d6fe 75590659
Wrote deciphered text.
$ ../tools/inflate.py 
...
azz' union select 1,1e10,1,1,1 #

**Fallback:** If the compressed sizes do not match, then the data is different and the attack will not work.

### analysis: Rich Project (command 2)

We are given a link to a website. One of the first things we do is check for a robots.txt and we find: We download and try to extract top\_secret.zip but it is encrypted. We can see the filenames though: This indicates that there is a master password somewhere which will give us the zip password. But we can also see that it contains html/js/\* which likely is the same contents as the files under js/ on the live server. This allows us to attempt to break the ZIP encryption using a known plaintext

```bash
wget http://{target_ip}/js/ie10-viewport-bug-workaround.js
wget http://{target_ip}/top_secret.zip
zip pt.zip ie10-viewport-bug-workaround.js
src/bkcrack -C top_secret.zip -c html/js/ie10-viewport-bug-workaround.js -P pt.zip -p ie10-viewport-bug-workaround.js
Generated 4194304 Z values.
[17:53:19] Z reduction using 414 extra bytes of known plaintext
100.0 % (414 / 414)
22536 values remaining.
[17:53:22] Attack on 22536 Z values at index 13
10.6 % (2396 / 22536)
[17:53:51] Keys
c9a99496 d9c6d6fe 75590659
```

**Expected:** User-agent : *
Disallow: /top_secret.zip
Disallow: /
...
$ src/bkcrack -C top_secret.zip -c __SECRET__/flag.php -k c9a99496 d9c6d6fe 75590659 -d flag.php
[17:56:45] Keys
c9a99496 d9c6d6fe 75590659
Wrote deciphered text.
$ ../tools/inflate.py 
...
azz' union select 1,1e10,1,1,1 #

**Fallback:** If the compressed sizes do not match, then the data is different and the attack will not work.

### analysis: Rich Project (command 3)

We are given a link to a website. One of the first things we do is check for a robots.txt and we find: We download and try to extract top\_secret.zip but it is encrypted. We can see the filenames though: This indicates that there is a master password somewhere which will give us the zip password. But we can also see that it contains html/js/\* which likely is the same contents as the files under js/ on the live server. This allows us to attempt to break the ZIP encryption using a known plaintext

Documented artifact:

**Expected:** User-agent : *
Disallow: /top_secret.zip
Disallow: /
...
$ src/bkcrack -C top_secret.zip -c __SECRET__/flag.php -k c9a99496 d9c6d6fe 75590659 -d flag.php
[17:56:45] Keys
c9a99496 d9c6d6fe 75590659
Wrote deciphered text.
$ ../tools/inflate.py 
...
azz' union select 1,1e10,1,1,1 #

**Fallback:** If the compressed sizes do not match, then the data is different and the attack will not work.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2019/rich_project/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/rich_project/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
