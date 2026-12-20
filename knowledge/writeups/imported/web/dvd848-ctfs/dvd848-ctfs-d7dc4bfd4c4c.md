# KipodStab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B2718859C9F2DD9`
> Repository: Dvd848/CTFs
> Original path: 2019_KipodAfterFree/KipodStab.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/KipodStab.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 KipodAfterFree
**Difficulty:** 

## Description

The one who stabbed me will never be exposed.

## Concept

The one who stabbed me will never be exposed.

## Objective

Reproduce the documented solution for KipodStab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

curl, python, file, docker

## Phases

### exploitation: Solution

Entering the provided link, we are presented with the Apache2 Debian Default Page ("It works!"). After basic enumeration did not lead anywhere, the next step was calling dirseach - a lightweight dirbuster clone which searches for common file names. Apart from index.html, the only other valid result is /Dockerfile, let's check it out: In retrospective, there was a hint in the page pointing to Docker:

```bash
root@kali:/media/sf_CTFs/kaf/KipodStab# curl http://ctf.kaf.sh:3040/Dockerfile
FROM httpd:alpine

WORKDIR /usr/local/apache2/htdocs/

COPY . .

# Flag is <REDACTED_FLAG>
```

**Expected:** root@kali:/media/sf_CTFs/kaf/KipodStab# python3 ~/utils/dirsearch/dirsearch.py -u http://ctf.kaf.sh:3040/ -e *

 _|. _ _  _  _  _ _|_    v0.3.8
(_||| _) (/_(_|| (_| )

Extensions: – | Threads: 10 | Wordlist size: 6040

Error Log: /hdd2/utils/dirsearch/logs/errors-19-12-20_20-47-36.log

Target: http://ctf.kaf.sh:3040/

[20:47:36] Starting:
[20:47:39] 403 -  199B  - /.htaccess-dev
[20:47:39] 403 -  199B  - /.ht_wsr.txt
[20:47:39] 403 -  199B  - /.hta
[20:47:39] 403 -  199B  - /.htaccess-local
[20:47:39] 403 -  199B  - /.htaccess.BAK
[20:47:39] 403 -  199B  - /.htaccess-marco
[20:47:39] 403 -  199B  - /.htaccess.bak1
[20:47:39] 403 -  199B  - /.htaccess.orig
[20:47:39] 403 -  199B  - /.htaccess.old
[20:47:39] 403 -  199B  - /.htaccess.save
[20:47:39] 403 -  199B  - /.htaccess.sample
[20:47:39] 403 -  199B  - /.htaccess.txt
[20:47:39] 403 -  199B  - /.htaccess_extra
[20:47:39] 403 -  199B  - /.htaccess_orig
[20:47:39] 403 -  199B  - /.htaccess_sc
[20:47:39] 403 -  199B  - /.htaccessBAK
[20

### exploitation: Solution (command 2)

Entering the provided link, we are presented with the Apache2 Debian Default Page ("It works!"). After basic enumeration did not lead anywhere, the next step was calling dirseach - a lightweight dirbuster clone which searches for common file names. Apart from index.html, the only other valid result is /Dockerfile, let's check it out: In retrospective, there was a hint in the page pointing to Docker:

```bash
root@kali:/media/sf_CTFs/kaf/KipodStab# curl http://ctf.kaf.sh:3040/ -s | grep docker
          found by accessing the manual if the apache2-doc
```

**Expected:** root@kali:/media/sf_CTFs/kaf/KipodStab# python3 ~/utils/dirsearch/dirsearch.py -u http://ctf.kaf.sh:3040/ -e *

 _|. _ _  _  _  _ _|_    v0.3.8
(_||| _) (/_(_|| (_| )

Extensions: – | Threads: 10 | Wordlist size: 6040

Error Log: /hdd2/utils/dirsearch/logs/errors-19-12-20_20-47-36.log

Target: http://ctf.kaf.sh:3040/

[20:47:36] Starting:
[20:47:39] 403 -  199B  - /.htaccess-dev
[20:47:39] 403 -  199B  - /.ht_wsr.txt
[20:47:39] 403 -  199B  - /.hta
[20:47:39] 403 -  199B  - /.htaccess-local
[20:47:39] 403 -  199B  - /.htaccess.BAK
[20:47:39] 403 -  199B  - /.htaccess-marco
[20:47:39] 403 -  199B  - /.htaccess.bak1
[20:47:39] 403 -  199B  - /.htaccess.orig
[20:47:39] 403 -  199B  - /.htaccess.old
[20:47:39] 403 -  199B  - /.htaccess.save
[20:47:39] 403 -  199B  - /.htaccess.sample
[20:47:39] 403 -  199B  - /.htaccess.txt
[20:47:39] 403 -  199B  - /.htaccess_extra
[20:47:39] 403 -  199B  - /.htaccess_orig
[20:47:39] 403 -  199B  - /.htaccess_sc
[20:47:39] 403 -  199B  - /.htaccessBAK
[20

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_KipodAfterFree/KipodStab.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/KipodStab.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
