# Recon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C59EA4FB5C46AE0`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/HackTheBox/Mirai/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Mirai/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTFs
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} -oN init.nmap nmap -sC -sV {target_ip} --min-rate 10000 -p- I looking at some vulnerabilities here, but nothing popped up. Instead, lets look back at port 80

## Concept

nmap -sC -sV {target_ip} -oN init.nmap nmap -sC -sV {target_ip} --min-rate 10000 -p- I looking at some vulnerabilities here, but nothing popped up. Instead, lets look back at port 80

## Objective

Reproduce the documented solution for Recon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- gobuster

## Tools

nmap, gobuster, wget, python, strings, file

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN init.nmap nmap -sC -sV {target_ip} --min-rate 10000 -p- I looking at some vulnerabilities here, but nothing popped up. Instead, lets look back at port 80

**Expected:** Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-27 21:38 EDT
Nmap scan report for {target_ip}
Host is up (0.050s latency).
Not shown: 997 closed ports
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 6.7p1 Debian 5+deb8u3 (protocol 2.0)
| ssh-hostkey: 
|   1024 aa:ef:5c:e0:8e:86:97:82:47:ff:4a:e5:40:18:90:c5 (DSA)
|   2048 e8:c1:9d:c5:43:ab:fe:61:23:3b:d7:e4:af:9b:74:18 (RSA)
|   256 b6:a0:78:38:d0:c8:10:94:8b:44:b2:ea:a0:17:42:2b (ECDSA)
|_  256 4d:68:40:f7:20:c4:e5:52:80:7a:44:38:b8:a2:a7:52 (ED25519)
53/tcp open  domain  dnsmasq 2.76
| dns-nsid: 
|_  bind.version: dnsmasq-2.76
80/tcp open  http    lighttpd 1.4.35
|_http-server-header: lighttpd/1.4.35
|_http-title: Site doesn't have a title (text/html; charset=UTF-8).
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 17.04 seconds
...
Starting Nmap 7.91 ( https://nmap.org ) at 2021-03-27 21:41 EDT
Warning: {target_ip} giving up on port because retransmission cap hit (10).
Verbosity Increased to 1.
Completed Service scan at 21:41, 11.17s elapsed (6 services on 1 host)
NSE:

### analysis: gobuster

Since there is nothing initially for port 80, lets scan to see if anything else is there gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt

**Expected:** ===============================================================
Gobuster v3.1.0
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://{target_ip}/
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.1.0
[+] Timeout:                 10s
===============================================================
2021/03/27 22:25:43 Starting gobuster in directory enumeration mode
===============================================================
/admin                (Status: 301) [Size: 0] [--> http://{target_ip}/admin/]
/versions             (Status: 200) [Size: 13]                               
                                                                             
==================================================

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/HackTheBox/Mirai/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/HackTheBox/Mirai/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
