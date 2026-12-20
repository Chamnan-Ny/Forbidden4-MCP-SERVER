---
id: challenge-walkthrough-fde26a
name: Walkthrough (5142f9)
description: 1,Recon Page check Then we would find /nibbleblog/ By search this version, I found Nibbleblog 4.0.3 - Arbitrary File Upload (CVE-2015-6967) So let's exploit it. In this place, we need the credentials of admin in the page http://{target_ip}/nibbleblog/admin.php I try the default passwords and get the target admin:nibbles Then we just run the exploit script and get the shell python3 exploit.py --url http://{target_ip}/nibbleblog/ --username admin --password nibbles --payload shell.php That means, we can just change the monitor.sh to a shell script and we can run it with root just change the file
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [gobuster, python, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-5365779ab638
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-5365779ab638.json` (`TECH-3C39EC99D03D1C59`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.2 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 c4:f8:ad:e8:f8:04:77:de:cf:15:0d:63:0a:18:7e:49 (RSA) | 256 22:8f:b1:97:bf:0f:17:08:fc:7e:2c:8f:e9:77:3a:48 (ECDSA) |_ 256 e6:ac:27:a3:b5:a9:f1:12:3c:34:a5:5d:5b:eb:3d:e9 (ED25519) 80/tcp open http Apache httpd 2.4.18 ((Ubuntu)) |_http-server-header: Apache/2.4.18 (Ubuntu) |_http-title: Site doesn't have a title (text/html). Service Info: OS: Linux; CPE: cpe:/o:linux:linu

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Hello world!

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
gobuster dir -u http://{target_ip}/nibbleblog/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
===============================================================
Gobuster v3.6
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://{target_ip}/nibbleblog/
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.6
[+] Timeout:                 10s
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
/content              (Status: 301) [Size: 323] [--> http://{target_ip}/nibbleblog/content/]
/themes               (Status: 301) [Size: 322] [--> http://{target_ip}/nibbleblog/themes/]
/admin                (Status: 301) [Size: 321] [--> http://{target_ip}/nibbleblog/admin/]
/plugins              (Status: 301) [Size: 323] [--> http://{target_ip}/nibbleblog/plugins/]
/README               (Status: 200) [Size: 4628]
/languages            (Status: 301) [Size: 325] [--> http://{target_ip}/nibbleblog/languages/]
```

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: ====== Nibbleblog ====== Version: v4.0.3 Codename: Coffee Release date: 2014-04-01 Site: http://www.nibbleblog.com Blog: http://blog.nibbleblog.com Help & Support: http://forum.nibbleblog.com Documentation: http://docs.nibbleblog.com

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: sudo -l Matching Defaults entries for nibbler on Nibbles: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User nibbler may run the following commands on Nibbles: (root) NOPASSWD: /home/nibbler/personal/stuff/monitor.sh

## Placeholders to review

`GET`, `README`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
