# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C63970188DA48623`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/MonitorsThree/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/MonitorsThree/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** CTF 11
**Difficulty:** 

## Description

ffuf -u http://monitorsthree.htb/FUZZ -w /usr/share/wordlists/SecLists/Discovery/Web-Content/common.txt From the ffuf scan, we did not find something interesting.But In the index page, we can find the login page. And from the Password recovery page, we have found the user admin exist. In this place, we can try to brute crake it , we let's check other way. We guess there would be other virtual host or sub-domain, So let's enumerate it by using ffuf. ffuf -u http://monitorsthree.htb -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-5000.txt -H "Host:FUZZ.monitorsthree.htb" -fw 3598 Luckily, we get the sub-domain cacti.monitorsthree.htb And we can get the version of cacti Version 1.2.26 | (c) 2004-2024 - The Cacti Group So let's check it and find something could be exploited. Very sadly, there is only the exploits of version 1.2.22, so let's try some default credits. adm

## Concept

ffuf -u http://monitorsthree.htb/FUZZ -w /usr/share/wordlists/SecLists/Discovery/Web-Content/common.txt From the ffuf scan, we did not find something interesting.But In the index page, we can find the login page. And from the Password recovery page, we have found the user admin exist. In this place, we can try to brute crake it , we let's check other way. We guess there would be other virtual host or sub-domain, So let's enumerate it by using ffuf. ffuf -u http://monitorsthree.htb -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-5000.txt -H "Host:FUZZ.monitorsthree.htb" -fw 3598 Luckily, we get the sub-domain cacti.monitorsthree.htb And we can get the version of cacti Version 1.2.26 | (c) 2004-2024 - The Cacti Group So let's check it and find something could be exploited. Very sadly, there is only the exploits of version 1.2.22, so let's try some default credits. adm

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

ffuf, burpsuite, sqlmap, curl, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 22/tcp ssh
80/tcp http redirect to http://monitorsthree.htb/

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** marcus:x:1000:1000:Marcus:/home/marcus:/bin/bash

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
 PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
];

try {
    $pdo = new PDO($dsn, $username, $password, $options);
} catch (PDOException $e) {
    echo 'Connection failed: ' . $e->getMessage();

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
$database_type     = 'mysql';
$database_default  = 'cacti';
$database_hostname = 'localhost';
$database_username = 'cactiuser';
$database_password = 'cactiuser';`

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
netstat -ntlp

Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name    
tcp        0      0 {target_ip}:53           0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:8084            0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:3306          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:37887         0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:8200          0.0.0.0:*               LISTEN      -                   
tcp6       0      0 :::22                   :::*                    LISTEN      -                   
tcp6       0      0 :::80                   :::*                    LISTEN      -

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/MonitorsThree/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/MonitorsThree/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
