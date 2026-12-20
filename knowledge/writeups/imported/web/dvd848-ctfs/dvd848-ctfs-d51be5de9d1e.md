# Centeral

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-905BE761704072AF`
> Repository: Dvd848/CTFs
> Original path: 2023_AppSec-IL/Centeral.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_AppSec-IL/Centeral.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2023 AppSec IL
**Difficulty:** 

## Description

Our DevOps change how thier IDE to deploy new Python projects. It should be safe now. is it?

## Concept

Our DevOps change how thier IDE to deploy new Python projects. It should be safe now. is it?

## Objective

Reproduce the documented solution for Centeral and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file

## Phases

### exploitation: Solution

A website was attached. It said: The administrators might have uploaded some IDE metadata files together with the website files. We can check form them manually, but dirsearch is able to do the work for us: Browsing through the files, we find something interesting in workspace.xml: Let's read it: We decode the string to get the flag:

Documented artifact:

  
    
      STAGING ENVIROMENT. FOR DEVLOPMENT PURPOSES ONLY.
      If you need a license for you PyCharm IDE please contact IT.

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/appsec/Centeral]
└─$ dirsearch -u https://centeral.appsecil.ctf.today/

  _|. _ _  _  _  _ _|_    v0.4.3.post1
 (_||| _) (/_(_|| (_| )

Extensions: php, aspx, jsp, html, js | HTTP method: GET | Threads: 25 | Wordlist size: 11460

Output File: /media/sf_CTFs/appsec/Centeral/reports/https_centeral.appsecil.ctf.today/__23-05-17_09-47-47.txt

Target: https://centeral.appsecil.ctf.today/

[09:47:47] Starting:
[09:47:56] 403 -  292B  - /.ht_wsr.txt
[09:47:56] 403 -  292B  - /.htaccess.bak1
[09:47:56] 403 -  292B  - /.htaccess.sample
[09:47:56] 403 -  292B  - /.htaccess.orig
[09:47:56] 403 -  292B  - /.htaccess_orig
[09:47:56] 403 -  292B  - /.htaccessOLD
[09:47:56] 403 -  292B  - /.htaccess_extra
[09:47:56] 403 -  292B  - /.htaccessOLD2
[09:47:56] 403 -  292B  - /.html
[09:47:56] 403 -  292B  - /.htm
[09:47:56] 403 -  292B  - /.htpasswd_test
[09:47:56] 403 -  292B  - /.htpasswds
[09:47:56] 403 -  292B  - /.htaccessBAK
[09:47:56] 403 -  292B  - /.htaccess_sc
[09

### exploitation: Solution (command 2)

A website was attached. It said: The administrators might have uploaded some IDE metadata files together with the website files. We can check form them manually, but dirsearch is able to do the work for us: Browsing through the files, we find something interesting in workspace.xml: Let's read it: We decode the string to get the flag:

```bash
┌──(user@kali)-[/media/sf_CTFs/appsec/Centeral]
└─$ curl -s https://centeral.appsecil.ctf.today/.idea/workspace.xml | grep -i flag
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/appsec/Centeral]
└─$ dirsearch -u https://centeral.appsecil.ctf.today/

  _|. _ _  _  _  _ _|_    v0.4.3.post1
 (_||| _) (/_(_|| (_| )

Extensions: php, aspx, jsp, html, js | HTTP method: GET | Threads: 25 | Wordlist size: 11460

Output File: /media/sf_CTFs/appsec/Centeral/reports/https_centeral.appsecil.ctf.today/__23-05-17_09-47-47.txt

Target: https://centeral.appsecil.ctf.today/

[09:47:47] Starting:
[09:47:56] 403 -  292B  - /.ht_wsr.txt
[09:47:56] 403 -  292B  - /.htaccess.bak1
[09:47:56] 403 -  292B  - /.htaccess.sample
[09:47:56] 403 -  292B  - /.htaccess.orig
[09:47:56] 403 -  292B  - /.htaccess_orig
[09:47:56] 403 -  292B  - /.htaccessOLD
[09:47:56] 403 -  292B  - /.htaccess_extra
[09:47:56] 403 -  292B  - /.htaccessOLD2
[09:47:56] 403 -  292B  - /.html
[09:47:56] 403 -  292B  - /.htm
[09:47:56] 403 -  292B  - /.htpasswd_test
[09:47:56] 403 -  292B  - /.htpasswds
[09:47:56] 403 -  292B  - /.htaccessBAK
[09:47:56] 403 -  292B  - /.htaccess_sc
[09

### exploitation: Solution (command 3)

A website was attached. It said: The administrators might have uploaded some IDE metadata files together with the website files. We can check form them manually, but dirsearch is able to do the work for us: Browsing through the files, we find something interesting in workspace.xml: Let's read it: We decode the string to get the flag:

```bash
┌──(user@kali)-[/media/sf_CTFs/appsec/Centeral]
└─$ curl -s https://centeral.appsecil.ctf.today/get_flag.py
# Importing module
import base64

EncodedPwd = "QXBwU2VjLUlMe0QwX04wN19UcjdzdF9CbGlubGl5X0lEM30="

print(base64.b64decode(EncodedPwd))
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/appsec/Centeral]
└─$ dirsearch -u https://centeral.appsecil.ctf.today/

  _|. _ _  _  _  _ _|_    v0.4.3.post1
 (_||| _) (/_(_|| (_| )

Extensions: php, aspx, jsp, html, js | HTTP method: GET | Threads: 25 | Wordlist size: 11460

Output File: /media/sf_CTFs/appsec/Centeral/reports/https_centeral.appsecil.ctf.today/__23-05-17_09-47-47.txt

Target: https://centeral.appsecil.ctf.today/

[09:47:47] Starting:
[09:47:56] 403 -  292B  - /.ht_wsr.txt
[09:47:56] 403 -  292B  - /.htaccess.bak1
[09:47:56] 403 -  292B  - /.htaccess.sample
[09:47:56] 403 -  292B  - /.htaccess.orig
[09:47:56] 403 -  292B  - /.htaccess_orig
[09:47:56] 403 -  292B  - /.htaccessOLD
[09:47:56] 403 -  292B  - /.htaccess_extra
[09:47:56] 403 -  292B  - /.htaccessOLD2
[09:47:56] 403 -  292B  - /.html
[09:47:56] 403 -  292B  - /.htm
[09:47:56] 403 -  292B  - /.htpasswd_test
[09:47:56] 403 -  292B  - /.htpasswds
[09:47:56] 403 -  292B  - /.htaccessBAK
[09:47:56] 403 -  292B  - /.htaccess_sc
[09

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_AppSec-IL/Centeral.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_AppSec-IL/Centeral.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
