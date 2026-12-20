# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13FBF01AAEDD9031`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/Vault/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Vault/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check Then I would check all the web-contents Because of the index page have something interesting We are proud to announce our first client: Sparklays (Sparklays.com still under construction) So I guess there would be /sparklays, Then I get the code 403 forbidden. http://{target_ip}/sparklays/login.php There is nothing here, only the access denied here. http://{target_ip}/sparklays/admin.php But there seems like no POST request here.So there would nothing get back here. http://{target_ip}/sparklays/design/ There still a 403 code Forbidden here Then we can get into http://{target_ip}/sparklays/design/changelogo.php from design.html We can only upload the image file and we can check it from http://{target_ip}/sparklays/design/uploads/cat4.jpeg So this would be a upload and command injection.I found the filtering is on the file name, because I can't upload the php file or

## Concept

1,Recon Page check Then I would check all the web-contents Because of the index page have something interesting We are proud to announce our first client: Sparklays (Sparklays.com still under construction) So I guess there would be /sparklays, Then I get the code 403 forbidden. http://{target_ip}/sparklays/login.php There is nothing here, only the access denied here. http://{target_ip}/sparklays/admin.php But there seems like no POST request here.So there would nothing get back here. http://{target_ip}/sparklays/design/ There still a 403 code Forbidden here Then we can get into http://{target_ip}/sparklays/design/changelogo.php from design.html We can only upload the image file and we can check it from http://{target_ip}/sparklays/design/uploads/cat4.jpeg So this would be a upload and command injection.I found the filtering is on the file name, because I can't upload the php file or

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Prerequisites

- Install: apt-get install nmap

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, gobuster, burpsuite, curl, wget, netcat, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 7.2p2 Ubuntu 4ubuntu2.4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   2048 a6:9d:0f:7d:73:75:bb:a8:94:0a:b7:e3:fe:1f:24:f4 (RSA)
|   256 2c:7c:34:eb:3a:eb:04:03:ac:48:28:54:09:74:3d:27 (ECDSA)
|_  256 98:42:5f:ad:87:22:92:6d:72:e6:66:6c:82:c1:09:83 (ED25519)
80/tcp open  http    Apache httpd 2.4.18 ((Ubuntu))
|_http-server-header: Apache/2.4.18 (Ubuntu)
|_http-title: Site doesn't have a title (text/html; charset=UTF-8).
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip} -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -t 50 -x php

=====================================================
Gobuster v2.0.0              OJ Reeves (@TheColonial)
=====================================================
[+] Mode         : dir
[+] Url/Domain   : http://{target_ip}/
[+] Threads      : 100
[+] Wordlist     : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt
[+] Status codes : 200,204,301,302,307,403
[+] Extensions   : txt,html,php
[+] Timeout      : 10s
=====================================================
2018/11/04 05:24:14 Starting gobuster
=====================================================
/index.php (Status: 200)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip}/sparklays -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -x php

=====================================================
Gobuster v2.0.1              OJ Reeves (@TheColonial)
=====================================================
[+] Mode         : dir
[+] Url/Domain   : http://{target_ip}/sparklays/
[+] Threads      : 100
[+] Wordlist     : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt
[+] Status codes : 200,204,301,302,307,403
[+] Extensions   : php
[+] Timeout      : 10s
=====================================================
2019/03/27 21:13:17 Starting gobuster
=====================================================
/login.php (Status: 200)
/admin.php (Status: 200)
/design (Status: 301)
=====================================================
2018/11/06 09:28:34 Finished
=====================================================

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip}/sparklays/design -w /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt -x php,html -t 20

=====================================================
Gobuster v2.0.1              OJ Reeves (@TheColonial)
=====================================================
[+] Mode         : dir
[+] Url/Domain   : http://{target_ip}/sparklays/design/
[+] Threads      : 20
[+] Wordlist     : /usr/share/wordlists/dirbuster/directory-list-2.3-small.txt
[+] Status codes : 200,204,301,302,307,403
[+] Extensions   : php,html
[+] Timeout      : 10s
=====================================================
2019/03/28 06:56:46 Starting gobuster
=====================================================
/uploads (Status: 301)
/design.html (Status: 200)
=====================================================
2018/11/06 09:31:34 Finished
=====================================================

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
ens192    Link encap:Ethernet  HWaddr 00:50:56:b9:87:2f  
          inet addr:{target_ip}  Bcast:{target_ip}  Mask:{target_ip}
          inet6 addr: fe80::250:56ff:feb9:872f/64 Scope:Link
          inet6 addr: dead:beef::250:56ff:feb9:872f/64 Scope:Global
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:360406 errors:0 dropped:0 overruns:0 frame:0
          TX packets:356115 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:58641123 (58.6 MB)  TX bytes:171116484 (171.1 MB)

lo        Link encap:Local Loopback  
          inet addr:127.0.0.1  Mask:{target_ip}
          inet6 addr: ::1/128 Scope:Host
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:34632 errors:0 dropped:0 overruns:0 frame:0
          TX packets:34632 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:2587256 (2.5 MB)  TX bytes:2587256 (2.5 MB)

virbr0    Link encap:Ethernet  HWaddr fe:54:00:17:ab:49  
          inet addr:{target_ip}  Bcast:{target_ip}  Mask:{target_ip}
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:34 err

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
time for i in $(seq 1 254); do (ping -c 1 192.168.122.${i} | grep "bytes from" &); done

64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=0.036 ms
64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=0.861 ms
64 bytes from {target_ip}: icmp_seq=1 ttl=64 time=1.05 ms

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/Vault/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Vault/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
