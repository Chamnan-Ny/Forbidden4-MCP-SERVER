---
id: challenge-wonderland-anthares-writeups-d938ad
name: Wonderland - Anthares WriteUps
description: > Source: https://anthares101.com/TryHackMe%21/Wonderland/ # Wonderland [ ](/assets/resources/TryHackMe!/Wonderland-resources.zip "Download resources") [Link to the room](https://tryhackme.com/room/wonderland)
category: web
triggers: [wonderland - anthares writeups, web, wonderland, anthares, writeups]
tools: [curl]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-e94a71180c84
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Wonderland - Anthares WriteUps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-e94a71180c84.json` (`TECH-3C109AAEF2B6E35F`)
**Source validation:** `imported`

## When to use

- Wonderland - Anthares WriteUps
- web

## Steps

### 1. Nmap scan

# Nmap 7.91 scan initiated Mon Mar 8 11:54:32 2021 as: nmap -sC -sV -oN nmap.txt 10.10.176.220 Nmap scan report for 10.10.176.220 Host is up (0.082s latency). Not shown: 998 closed ports PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 8e:ee:fb:96:ce:ad:70:dd:05:a9:3b:0d:b0:71:b8:63 (RSA) | 256 7a:92:79:44:16:4f:20:43:50:a9:a8:47:e2:c2:be:84 (ECDSA) |_ 256 00:0b:80:44:e6:3d:4b:69:47:92:2c:55:14:7e:2a:c9 (ED25519) 80/tcp open http Golang net/http server (Go-IPFS json-rpc or InfluxDB API) |_http-title: Follow the white rabbit. Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel Service detection performed. Please

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Gobuster scan

I noticed that maybe that `r` directory could end up forming a word so i started scanning: =============================================================== Gobuster v3.0.1 by OJ Reeves (@TheColonial) & Christian Mehlmauer (@_FireFart_) =============================================================== [+] Url: http://10.10.176.220/ [+] Threads: 10 [+] Wordlist: /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt [+] Status codes: 200,204,301,302,307,401,403 [+] User Agent: gobuster/3.0.1 [+] Timeout: 10s =============================================================== 2021/03/08 11:57:50 Starting gobuster =============================================================== /img (Status: 301)

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Looking around the rabbit hole

After getting into http://10.10.176.220/r/a/b/b/i/t/ and inspecting the page i found a hidden p tag with this in it: alice:HowDothTheLittleCrocodileImproveHisShiningTail Maybe ssh password (?)

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. SSH access

### alice Well looks like it is. I could get access to the machine through ssh using the above credentials yeah! Ok in `/home/alice` directory i found `root.txt` and `walrus_and_the_carpenter.py`. That last python file can be executed as the user `rabbit`. It just print random lines of a poem. alice@wonderland:~$ sudo -l Matching Defaults entries for alice on wonderland: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User alice may run the following commands on wonderland: (rabbit) /usr/bin/python3.6 /home/alice/walrus_and_the_carpenter.py The file have the next line `import random` which is a relative path so... i think we c

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
