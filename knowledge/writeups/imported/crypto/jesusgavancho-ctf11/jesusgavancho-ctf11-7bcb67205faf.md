# Akerva

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-941BD0B0AE7B2FBA`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/fortresses/Akerva/Tutorial/Tut1/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/fortresses/Akerva/Tutorial/Tut1/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF 11
**Difficulty:** 

## Description

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.html [+] The external WP-Cron seems to be enabled: http://{target_ip}/wp-cron.php [+] WordPress version 5.4 identified (Insecure, released on 2020-03-31). [+] WordPress theme in use: twentyfifteen [+]

## Concept

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.html [+] The external WP-Cron seems to be enabled: http://{target_ip}/wp-cron.php [+] WordPress version 5.4 identified (Insecure, released on 2020-03-31). [+] WordPress theme in use: twentyfifteen [+]

## Objective

Reproduce the documented solution for Akerva and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First of all
- First of all (command 2)
- First of all (command 3)

## Tools

nmap, ffuf, curl, wget, python, file, dcode

## Phases

### analysis: First of all

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction
...
## Plain Sight
...
## Take a Look Around

在 udp 扫描结果中发现了 snmp 服务，进行探测
...
尝试更换其他协议进行请求，比如 `POST`

### analysis: First of all (command 2)

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction
...
## Plain Sight
...
## Take a Look Around

在 udp 扫描结果中发现了 snmp 服务，进行探测
...
尝试更换其他协议进行请求，比如 `POST`

### analysis: First of all (command 3)

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction
...
## Plain Sight
...
## Take a Look Around

在 udp 扫描结果中发现了 snmp 服务，进行探测
...
尝试更换其他协议进行请求，比如 `POST`

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/fortresses/Akerva/Tutorial/Tut1/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/fortresses/Akerva/Tutorial/Tut1/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
