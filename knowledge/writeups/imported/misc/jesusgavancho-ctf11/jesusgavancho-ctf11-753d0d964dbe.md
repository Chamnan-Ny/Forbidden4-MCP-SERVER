# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6CC77288F17D203`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/UpDown/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/UpDown/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check I guess there is something about command injection, so I try the payload 127.0.0.1;id But it gives me the message Hacking attempt was detected ! And it is detected by the back end and i try to find the restricted symbol is ; or any format that is not an IP address. There is also some hints siteisup.htb, I can enumerate all the valid sub-domains here. ffuf -u http://siteisup.htb -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host:FUZZ.siteisup.htb" -fs 1131 Then we get the sub-domain dev.siteisup.htb But we can only get code 403 Forbidden for http://dev.siteisup.htb Base on on the source code analysis, there are a few things I can try. First, I’ll use an extension like Modify Header Value to set a the custom header: Then we can get the page: But seems like not worked here. Typically I think of needing a file to end in .php (or .ph3

## Concept

1,Recon Page check I guess there is something about command injection, so I try the payload 127.0.0.1;id But it gives me the message Hacking attempt was detected ! And it is detected by the back end and i try to find the restricted symbol is ; or any format that is not an IP address. There is also some hints siteisup.htb, I can enumerate all the valid sub-domains here. ffuf -u http://siteisup.htb -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host:FUZZ.siteisup.htb" -fs 1131 Then we get the sub-domain dev.siteisup.htb But we can only get code 403 Forbidden for http://dev.siteisup.htb Base on on the source code analysis, there are a few things I can try. First, I’ll use an extension like Modify Header Value to set a the custom header: Then we can get the page: But seems like not worked here. Typically I think of needing a file to end in .php (or .ph3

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

ffuf, dirb, netcat, python, strings, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   3072 9e:1f:98:d7:c8:ba:61:db:f1:49:66:9d:70:17:02:e7 (RSA)
|   256 c2:1c:fe:11:52:e3:d7:e5:f7:59:18:6b:68:45:3f:62 (ECDSA)
|_  256 5f:6e:12:67:0a:66:e8:e2:b7:61:be:c4:14:3a:d3:8e (ED25519)
80/tcp open  http    Apache httpd 2.4.41 ((Ubuntu))
|_http-title: Is my Website up ?
|_http-server-header: Apache/2.4.41 (Ubuntu)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
ffuf -u http://siteisup.htb/FUZZ -w /usr/share/wordlists/dirb/common.txt

        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v2.1.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : http://siteisup.htb/FUZZ
 :: Wordlist         : FUZZ: /usr/share/wordlists/dirb/common.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200-299,301,302,307,401,403,405,500
________________________________________________

.htaccess               [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 17ms]
                        [Status: 200, Size: 1131, Words: 186, Lines: 40, Duration: 1906ms]
.htpasswd               [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 2021ms]
.hta                    [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 2044ms]
dev                     [Status: 301, Size: 310, Words: 20, Lines: 10, Duration: 10ms]
index.php               [Status: 200, Size: 1131, Words: 186, Lines: 40, Duration: 15ms]
server-status           [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 7ms]
:: Progress: [4614/4614] :: Job [1/1] :: 1142 req/sec :: Duration: [0:00:05] :: Errors: 0 ::
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
ffuf -u http://siteisup.htb/dev/FUZZ -w /usr/share/wordlists/dirb/common.txt

        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v2.1.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : http://siteisup.htb/dev/FUZZ
 :: Wordlist         : FUZZ: /usr/share/wordlists/dirb/common.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200-299,301,302,307,401,403,405,500
________________________________________________

.htaccess               [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 14ms]
.git/HEAD               [Status: 200, Size: 21, Words: 2, Lines: 2, Duration: 17ms]
index.php               [Status: 200, Size: 0, Words: 1, Lines: 1, Duration: 16ms]
.hta                    [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 1257ms]
                        [Status: 200, Size: 0, Words: 1, Lines: 1, Duration: 1260ms]
.htpasswd               [Status: 403, Size: 277, Words: 20, Lines: 10, Duration: 1261ms]
:: Progress: [4614/4614] :: Job [1/1] :: 75 req/sec :: Duration: [0:00:05] :: Errors: 0 ::
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
git-dumper http://siteisup.htb/dev/.git/ ./git-repo-dump
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/UpDown/git-repo-dump]
└─$ ls -al           
total 40
drwxrwxr-x 3 wither wither 4096 Feb  6 14:51 .
drwxrwxr-x 4 wither wither 4096 Feb  6 14:51 ..
drwxrwxr-x 7 wither wither 4096 Feb  6 14:51 .git
-rw-rw-r-- 1 wither wither  117 Feb  6 14:51 .htaccess
-rw-rw-r-- 1 wither wither   59 Feb  6 14:51 admin.php
-rw-rw-r-- 1 wither wither  147 Feb  6 14:51 changelog.txt
-rw-rw-r-- 1 wither wither 3145 Feb  6 14:51 checker.php
-rw-rw-r-- 1 wither wither  273 Feb  6 14:51 index.php
-rw-rw-r-- 1 wither wither 5531 Feb  6 14:51 stylesheet.css

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
cat .htaccess
SetEnvIfNoCase Special-Dev "only4dev" Required-Header
Order Deny,Allow
Deny from All
Allow from env=Required-Header
```

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/UpDown/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/UpDown/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
