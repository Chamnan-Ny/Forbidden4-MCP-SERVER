# Reconnaissaince

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15AD5D2166F84894`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Stocker/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Stocker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} We can add stocker.htb to /etc/hosts

## Concept

nmap -sC -sV {target_ip} We can add stocker.htb to /etc/hosts

## Objective

Reproduce the documented solution for Reconnaissaince and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- gobuster dir
- gobuster vhost

## Tools

nmap, gobuster, ffuf, burpsuite, file, exiftool, amass

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} We can add stocker.htb to /etc/hosts

```bash
Nmap scan report for {target_ip}
Host is up (0.075s latency).
Not shown: 998 closed tcp ports (conn-refused)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   3072 3d12971d86bc161683608f4f06e6d54e (RSA)
|   256 7c4d1a7868ce1200df491037f9ad174f (ECDSA)
|_  256 dd978050a5bacd7d55e827ed28fdaa3b (ED25519)
80/tcp open  http    nginx 1.18.0 (Ubuntu)
|_http-server-header: nginx/1.18.0 (Ubuntu)
|_http-title: Did not follow redirect to http://stocker.htb
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel
```

### analysis: gobuster dir

gobuster dir -u http://stocker.htb/ -w /usr/share/wordlists/dirbuster/director We don't find much, so I decide to do subdomain enumeration:

**Expected:** ===============================================================
Gobuster v3.3
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://stocker.htb/
[+] Method:                  GET
[+] Threads:                 100
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.3
[+] Timeout:                 10s
===============================================================
2023/05/06 15:06:51 Starting gobuster in directory enumeration mode
===============================================================
/img                  (Status: 301) [Size: 178] [--> http://stocker.htb/img/]
/css                  (Status: 301) [Size: 178] [--> http://stocker.htb/css/]
/js                   (Status: 301) [Size: 178] [--> http://stocker.htb/js/]
/fonts                (Status: 301) [Size: 178] [--> h

### analysis: gobuster vhost

Because the machine doesn't have DNS, we enumerate vhosts instead by parsing subdomains and looking for content on those pages gobuster vhost -u http://stocker.htb/ -w /usr/share/wordlists/amass/bitquark_subdomains_top100K.txt --append-domain -t 100 We find a dev subdomain with a login page.

**Expected:** ===============================================================
Gobuster v3.3
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:             http://stocker.htb/
[+] Method:          GET
[+] Threads:         100
[+] Wordlist:        /usr/share/wordlists/amass/bitquark_subdomains_top100K.txt
[+] User Agent:      gobuster/3.3
[+] Timeout:         10s
[+] Append Domain:   true
===============================================================
2023/05/06 15:10:53 Starting gobuster in VHOST enumeration mode
===============================================================
Found: dev.stocker.htb Status: 302 [Size: 28] [--> /login]
===============================================================
2023/05/06 15:12:00 Finished
===============================================================

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Stocker/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Stocker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
