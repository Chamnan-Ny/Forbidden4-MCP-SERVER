# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF50DE206DD99612`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Nocturnal/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Nocturnal/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

Page check After upload a pdf file, we can press that name to check the file http://nocturnal.htb/view.php?username=wither&file=test.pdf In this place, we can try to ffuf the web-content to check is there anything else here. We can get a interesting file here nocturnal.htb/view.php?username=amanda&file=privacy.odt Then we get the valid credit amanda:arHkG7HAI68X8s1J And after login with this credit, we can access into something new Then we finally access into the admin page Then we can also backup the system and download it We can also check the source code of these services. From the backup, we can find a database file here nocturnal_database.db We can find a few hashes here, and only the password of tobias could be cracked tobias:slowmotionapocalypse And we can use the ssh to login and get the user shell. 2, shell as root There is a port 8080 seems like be our targets Let's port forwar

## Concept

Page check After upload a pdf file, we can press that name to check the file http://nocturnal.htb/view.php?username=wither&file=test.pdf In this place, we can try to ffuf the web-content to check is there anything else here. We can get a interesting file here nocturnal.htb/view.php?username=amanda&file=privacy.odt Then we get the valid credit amanda:arHkG7HAI68X8s1J And after login with this credit, we can access into something new Then we finally access into the admin page Then we can also backup the system and download it We can also check the source code of these services. From the backup, we can find a database file here nocturnal_database.db We can find a few hashes here, and only the password of tobias could be cracked tobias:slowmotionapocalypse And we can use the ssh to login and get the user shell. 2, shell as root There is a port 8080 seems like be our targets Let's port forwar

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

ffuf, python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.12 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   3072 20:26:88:70:08:51:ee:de:3a:a6:20:41:87:96:25:17 (RSA)
|   256 4f:80:05:33:a6:d4:22:64:e9:ed:14:e3:12:bc:96:f1 (ECDSA)
|_  256 d9:88:1f:68:43:8e:d4:2a:52:fc:f0:66:d4:b9:ee:6b (ED25519)
80/tcp open  http    nginx 1.18.0 (Ubuntu)
|_http-server-header: nginx/1.18.0 (Ubuntu)
|_http-title: Did not follow redirect to http://nocturnal.htb/
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Dear Amanda,
Nocturnal has set the following temporary password for you: arHkG7HAI68X8s1J. This password has been set for all our services, so it is essential that you change it on your first login to ensure the security of your account and our infrastructure.
The file has been created and provided by Nocturnal's IT team. If you have any questions or need additional assistance during the password change process, please do not hesitate to contact us.
Remember that maintaining the security of your credentials is paramount to protecting your information and that of the company. We appreciate your prompt attention to this matter.

Yours sincerely,
Nocturnal's IT team

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** tobias@nocturnal:~$ sudo -l
[sudo] password for tobias: 
Sorry, user tobias may not run sudo on nocturnal.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
tobias@nocturnal:~$ netstat -ntlp
(Not all processes could be identified, non-owned process info
 will not be shown, you would have to be root to see it all.)
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name    
tcp        0      0 127.0.0.1:8080          0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      -                   
tcp        0      0 {target_ip}:53           0.0.0.0:*               LISTEN      -                   
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:25            0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:33060         0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:3306          0.0.0.0:*               LISTEN      -                   
tcp        0      0 127.0.0.1:587           0.0.0.0:*               LISTEN      -                   
tcp6       0      0 :::22                   :::*                    LISTEN      -

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Nocturnal/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Nocturnal/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
