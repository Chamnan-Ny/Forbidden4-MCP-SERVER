# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5CD754049F02D623`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/Heal/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Heal/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check In this page, the login button or register button didn't work in this place.There is no any post response here. From the source code, I found the label "noscript", I think I can try to change it and check the effect of this script. By using the burp to catch the package, I found something interesting, By check /resume page, we can found And also, we can get another sub-domain http://take-survey.heal.htb/index.php/552933?lang=en And also, we can by submit the form to get the valid cookie and we can come to api.heal.htb to download files. From the /etc/passwd we found the valid user is ron We have known the version of this service, so we can use this LFI to check the configuration. Then by using the hashcat to crack it we get $2a$12$dUZ/O7KJT3.zE4TOK8p4RuxH3t.Bz45DSr7A94VLvY9SWx1GCSZnG:147258369 So I would continue to check the valid web-contents. By using fuff to check

## Concept

1,Recon Page check In this page, the login button or register button didn't work in this place.There is no any post response here. From the source code, I found the label "noscript", I think I can try to change it and check the effect of this script. By using the burp to catch the package, I found something interesting, By check /resume page, we can found And also, we can get another sub-domain http://take-survey.heal.htb/index.php/552933?lang=en And also, we can by submit the form to get the valid cookie and we can come to api.heal.htb to download files. From the /etc/passwd we found the valid user is ron We have known the version of this service, so we can use this LFI to check the configuration. Then by using the hashcat to crack it we get $2a$12$dUZ/O7KJT3.zE4TOK8p4RuxH3t.Bz45DSr7A94VLvY9SWx1GCSZnG:147258369 So I would continue to check the valid web-contents. By using fuff to check

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite, curl, file, hashcat, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 68:af:80:86:6e:61:7e:bf:0b:ea:10:52:d7:7a:94:3d (ECDSA)
|_  256 52:f4:8d:f1:c7:85:b6:6f:c6:5f:b2:db:a6:17:68:ae (ED25519)
80/tcp open  http    nginx 1.18.0 (Ubuntu)
|_http-title: Did not follow redirect to http://heal.htb/
|_http-server-header: nginx/1.18.0 (Ubuntu)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
In this place, There is a special word `cross-domain magic`, that means there is a sub-domain like a `api.example.com`

1. 跨域 (Cross-Domain) 的背景
在 Web 开发中，浏览器对跨域请求的限制是为了安全性。比如，从 https://example.com 请求 https://api.example.com 就属于跨域。如果没有正确的设置，浏览器会阻止这些请求。

跨域魔法（Cross-Domain Magic）可能指的是开发者利用某些技术或手段绕过或实现跨域请求。

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
test:
  <<: *default
  database: storage/test.sqlite3

production:
  <<: *default
  database: storage/development.sqlite3

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
sqlite> .tables
ar_internal_metadata  token_blacklists    
schema_migrations     users               
sqlite> select * from users;
1|ralph@heal.htb|$2a$12$dUZ/O7KJT3.zE4TOK8p4RuxH3t.Bz45DSr7A94VLvY9SWx1GCSZnG|2024-09-27 07:49:31.614858|2024-09-27 07:49:31.614858|Administrator|ralph|1
2|cooper@cooper.cooper|$2a$12$7W6nhIB6/hRdmbzTXt2qeuoSta6zxbhIun6jfkfqezHHGHjM/JX.y|2025-01-01 07:19:48.318586|2025-01-01 07:19:48.318586|cooper|cooper|0
3|cooper2@cooper.cooper|$2a$12$4Lm6RuaXlRIxkNYcq3ClrOtvM4kIE7pSC1yoJUSPOrCCiS.uteBla|2025-01-01 08:03:42.999713|2025-01-01 08:03:42.999713|cooper2|cooper2|0

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
db' => array(
                        'connectionString' => 'pgsql:host=localhost;port=5432;user=db_user;password=<REDACTED_SECRET>;dbname=survey;',
                        'emulatePrepare' => true,
                        'username' => 'db_user',
                        'password' => 'AdmiDi0_pA$$w0rd',
                        'charset' => 'utf8',
                        'tablePrefix' => 'lime_',
                ),

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
ron@heal:~$ netstat -ntlp
(Not all processes could be identified, non-owned process info
 will not be shown, you would have to be root to see it all.)
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name    
tcp        0      0 127.0.0.1:5432          0.0.0.0:*               LISTEN      -                   
tcp        0      0 {target_ip}:53           0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8300          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8301          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8302          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8600          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8500          0.0.0.0:*               LISTEN      -

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/Heal/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Heal/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
