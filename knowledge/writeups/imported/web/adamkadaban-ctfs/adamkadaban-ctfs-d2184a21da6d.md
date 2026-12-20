# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C628BCF2BE12DAF`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Sense/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Sense/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTFs
**Difficulty:** 

## Description

Looking at the source code of the site, we can see pfsense in many of the directories listed Makes sense considering this box is called "Sense"

## Concept

Looking at the source code of the site, we can see pfsense in many of the directories listed Makes sense considering this box is called "Sense"

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- gobuster
- nikto

## Tools

nmap, gobuster, nikto, netcat, python

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN Sense.nmap

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-11-25 05:13 EST
Nmap scan report for {target_ip}
Host is up (0.12s latency).
Not shown: 998 filtered ports
PORT    STATE SERVICE    VERSION
80/tcp  open  http       lighttpd 1.4.35
|_http-server-header: lighttpd/1.4.35
|_http-title: Did not follow redirect to https://{target_ip}/
|_https-redirect: ERROR: Script execution failed (use -d to debug)
443/tcp open  ssl/https?
|_ssl-date: TLS randomness does not represent time

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 118.18 seconds

### analysis: gobuster

gobuster dir -u https://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x txt,sh -k -o gobusterScan.txt I didn't scan for php extensions because gobuster looked like it was giving a 200 for all of them The -k is to ignore ssl verification (since we're going through https) /changelog.txt tells us that there is one vulnerability that hasn't been patched as a result of a failed update /system-users.txt tells us there should be a username rohit with the default company

**Expected:** ===============================================================
Gobuster v3.0.1
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@_FireFart_)
===============================================================
[+] Url:            https://{target_ip}/
[+] Threads:        10
[+] Wordlist:       /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Status codes:   200,204,301,302,307,401,403
[+] User Agent:     gobuster/3.0.1
[+] Extensions:     txt
[+] Timeout:        10s
===============================================================
2020/11/25 19:38:38 Starting gobuster
===============================================================
/themes (Status: 301)
/css (Status: 301)
/includes (Status: 301)
/javascript (Status: 301)
/changelog.txt (Status: 200)
/classes (Status: 301)
/widgets (Status: 301)
/tree (Status: 301)
/shortcuts (Status: 301)
/installer (Status: 301)
/wizards (Status: 301)
/csrf (Status: 301)
/system-users.txt (Status: 200)
/filebrowser (Status: 301)
/%7Echeckout

### analysis: nikto

nikto -host {target_ip} According to this, that means we can get directory traversal

Documented artifact:
- Nikto v2.1.6
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2020-11-25 17:57:32 (GMT-5)
---------------------------------------------------------------------------
+ Server: lighttpd/1.4.35
+ The anti-clickjacking X-Frame-Options header is not present.
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type
+ Root page / redirects to: https://{target_ip}/
+ No CGI Directories found (use '-C all' to force check all possible dirs)
+ Cookie PHPSESSID created without the httponly flag
+ Allowed HTTP Methods: OPTIONS, GET, HEAD, POST 
+ 7863 requests: 0 error(s) and 5 item(s) reported on remote host
+ End Time:           2020-11-25 18:13:42 (GMT-5) (970 seconds)
---------------------------------------------------------------------------
+ 1 host(s) tested

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Sense/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Sense/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
