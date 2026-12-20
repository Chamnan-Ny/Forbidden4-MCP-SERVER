# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39A870CA2514C8E7`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Academy/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Academy/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, recon ports scan: 22/tcp ssh 80/tcp http redirect to http://academy.htb/ 3306/tcp mysql page check From original index.php, we only get the /login.phpand register.php When we login with a normal account, there would nothing useful for us, but /admin is existed. web-contents enumerate By using fuff to enumerate the existed url, there is nothing useful for us.And we check the sub-domains, there is nothing for us. Let's check the sql-injection: In this place, we could not find any error sentences or output, so we could not know is there any sql injection. This time we gonna try to use burp to catch the package of response. The submitted information is very funny uid=wither&password=<REDACTED_SECRET> If we change the roleid to 1, we can create a admin account for us. In this place we get another sub-domain dev-staging-01.academy.htb We get into a debug or developer platform

## Concept

1, recon ports scan: 22/tcp ssh 80/tcp http redirect to http://academy.htb/ 3306/tcp mysql page check From original index.php, we only get the /login.phpand register.php When we login with a normal account, there would nothing useful for us, but /admin is existed. web-contents enumerate By using fuff to enumerate the existed url, there is nothing useful for us.And we check the sub-domains, there is nothing for us. Let's check the sql-injection: In this place, we could not find any error sentences or output, so we could not know is there any sql injection. This time we gonna try to use burp to catch the package of response. The submitted information is very funny uid=wither&password=<REDACTED_SECRET> If we change the roleid to 1, we can create a admin account for us. In this place we get another sub-domain dev-staging-01.academy.htb We get into a debug or developer platform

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

burpsuite, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
|DB_CONNECTION|"mysql"|
|DB_HOST|"127.0.0.1"|
|DB_PORT|"3306"|
|DB_DATABASE|"homestead"|
|DB_USERNAME|"homestead"|
|DB_PASSWORD|"secret"|

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=academy
DB_USERNAME=dev
DB_PASSWORD=mySup3rP4s5w0rd!!

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
21y4d:x:1003:1003::/home/21y4d:/bin/sh
ch4p:x:1004:1004::/home/ch4p:/bin/sh
g0blin:x:1005:1005::/home/g0blin:/bin/sh
mrb3n:x:1001:1001::/home/mrb3n:/bin/sh
cry0l1t3:x:1002:1002::/home/cry0l1t3:/bin/sh
egre55:x:1000:1000:egre55:/home/egre55:/bin/bash

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Group adm is used for system monitoring tasks. Members of this group can read many log files in /var/log, and can use xconsole. Historically, /var/log was /usr/adm (and later /var/adm), thus the name of the group.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
1. 08/12/2020 02:28:10 83 0 ? 1 sh "su mrb3n",
2. 08/12/2020 02:28:13 84 0 ? 1 su "mrb3n_Ac@d3my!",

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Matching Defaults entries for mrb3n on academy:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User mrb3n may run the following commands on academy:
    (ALL) /usr/bin/composer

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Academy/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Academy/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
