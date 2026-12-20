---
id: challenge-the-daily-bugle-3583a1
name: The Daily Bugle
description: nmap -p- -sV revealed: So ssh, a web server and mysql/mariadb. A quick check showed that default creds don't work with the remote db, and/or random hosts are not allowed to read it. The homepage of the webserver showed a Joomla site. Running joomscan against it (had to install it on kali) revealed the version as 3.7.0.
category: web
triggers: [the daily bugle, sql_injection, tryhackme, daily, bugle]
tools: [nmap, sqlmap, python, file, hashcat]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-a269f251f802
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Daily Bugle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-a269f251f802.json` (`TECH-FD636844E9568169`)
**Source validation:** `imported`

## When to use

- The Daily Bugle
- sql_injection
- TryHackMe

## Steps

### 1. recon

nmap -p- -sV revealed: So ssh, a web server and mysql/mariadb. A quick check showed that default creds don't work with the remote db, and/or random hosts are not allowed to read it. The homepage of the webserver showed a Joomla site. Running joomscan against it (had to install it on kali) revealed the version as 3.7.0.

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-29 06:44 UTC Nmap scan report for ip-10-10-213-186.eu-west-1.compute.internal ({target_ip}) Host is up (0.00076s latency). Not shown: 65532 closed ports PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.4 (protocol 2.0) 80/tcp open http Apache httpd 2.4.6 ((CentOS) PHP/5.6.40) 3306/tcp open mysql MariaDB (unauthorized) MAC Address: 02:13:6B:1F:86:78 (Unknown) Service detection performed. Please report any incorrect results at https://nmap.org

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
