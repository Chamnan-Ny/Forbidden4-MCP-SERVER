# old ftp directory, not used anymore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3B994EF66CB7532`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Admirer/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Admirer/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon port scan 21/tcp ftp vsftpd 3.0.3 22/tcp ssh OpenSSH 7.4p1 Debian 10+deb9u7 (protocol 2.0) 80/tcp http Apache httpd 2.4.25 ((Debian)) \ directory scan Let's try to get into that directory. Very sadly, we could not get into that page 403 Forbidden Let's come to check the ftp service, and check can we use the anonymous username to login.Unluckily, we don't have the right and get the Permission denied But it seems to need us to get the word list, I think it would be a rabbit hole. let's come to the robots.txt, maybe we can try to enumerate the files in the directory /admin-dir/ gobuster dir -u http://{target_ip}/admin-dir -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,txt,zip,html -t 20 -o ./gobuster-scan.txt' There is something useful: 2, shell as user Firstly we check the ftp account we successfully login and we get two files dump.sql html.tar.gz But we co

## Concept

1,Recon port scan 21/tcp ftp vsftpd 3.0.3 22/tcp ssh OpenSSH 7.4p1 Debian 10+deb9u7 (protocol 2.0) 80/tcp http Apache httpd 2.4.25 ((Debian)) \ directory scan Let's try to get into that directory. Very sadly, we could not get into that page 403 Forbidden Let's come to check the ftp service, and check can we use the anonymous username to login.Unluckily, we don't have the right and get the Permission denied But it seems to need us to get the word list, I think it would be a rabbit hole. let's come to the robots.txt, maybe we can try to enumerate the files in the directory /admin-dir/ gobuster dir -u http://{target_ip}/admin-dir -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,txt,zip,html -t 20 -o ./gobuster-scan.txt' There is something useful: 2, shell as user Firstly we check the ftp account we successfully login and we get two files dump.sql html.tar.gz But we co

## Objective

Reproduce the documented solution for old ftp directory, not used anymore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gobuster, wget, python, pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
User-agent: *

# This folder contains personal contacts and creds, so no one -not even robots- should see it - waldo
Disallow: /admin-dir

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
searchsploit OpenSSH 7.4p1       
---------------------------------------------------- ---------------------------------
 Exploit Title                                      |  Path
---------------------------------------------------- ---------------------------------
OpenSSH 2.3 < 7.7 - Username Enumeration            | linux/remote/45233.py
OpenSSH 2.3 < 7.7 - Username Enumeration (PoC)      | linux/remote/45210.py
OpenSSH < 7.4 - 'UsePrivilegeSeparation Disabled' F | linux/local/40962.txt
OpenSSH < 7.4 - agent Protocol Arbitrary Library Lo | linux/remote/40963.txt
OpenSSH < 7.7 - User Enumeration (2)                | linux/remote/45939.py
---------------------------------------------------- ---------------------------------
Shellcodes: No Results

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
##########
# admins #
##########
# Penny
Email: p.wise@admirer.htb

##############
# developers #
##############
# Rajesh
Email: r.nayyar@admirer.htb

# Amy
Email: a.bialik@admirer.htb

# Leonard
Email: l.galecki@admirer.htb

#############
# designers #
#############
# Howard
Email: h.helberg@admirer.htb

# Bernadette
Email: b.rauch@admirer.htb

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** [Internal mail account]
w.cooper@admirer.htb
fgJr6q#S\W:$P

[FTP account]
ftpuser
%n?4Wz}R$tTF7

[Wordpress account]
admin
w0rdpr3ss01!

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
$username = "waldo";
$password = <REDACTED_SECRET>"d6b";
$dbname = "admirerdb";

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
├── utility-scripts
│   ├── admin_tasks.php
│   ├── db_admin.php
│   ├── info.php
│   └── phptest.php
└── w4ld0s_s3cr3t_d1r
    ├── contacts.txt
    └── credentials.txt

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Admirer/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Admirer/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
