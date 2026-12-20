---
id: challenge-walkthrough-d2a3be
name: Walkthrough (9ff58e)
description: ffuf -u http://monitorsthree.htb/FUZZ -w /usr/share/wordlists/SecLists/Discovery/Web-Content/common.txt From the ffuf scan, we did not find something interesting.But In the index page, we can find the login page. And from the Password recovery page, we have found the user admin exist. In this place, we can try to brute crake it , we let's check other way. We guess there would be other virtual host or sub-domain, So let's enumerate it by using ffuf. ffuf -u http://monitorsthree.htb -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-5000.txt -H "Host:FUZZ.monitorsthree.htb" -f
category: misc
triggers: [walkthrough, networking, ctf 11]
tools: [ffuf, burpsuite, sqlmap, curl, python, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-189ddbf0674f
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

**Source:** `jesusgavancho-ctf11-189ddbf0674f.json` (`TECH-C63970188DA48623`)
**Source validation:** `imported`

## When to use

- Walkthrough
- networking
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 22/tcp ssh 80/tcp http redirect to http://monitorsthree.htb/

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** marcus:x:1000:1000:Marcus:/home/marcus:/bin/bash

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC, ]; try { $pdo = new PDO($dsn, $username, $password, $options); } catch (PDOException $e) { echo 'Connection failed: ' . $e->getMessage();

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: $database_type = 'mysql'; $database_default = 'cacti'; $database_hostname = 'localhost'; $database_username = 'cactiuser'; $database_password = 'cactiuser';`

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: netstat -ntlp Active Internet connections (only servers) Proto Recv-Q Send-Q Local Address Foreign Address State PID/Program name tcp 0 0 {target_ip}:53 0.0.0.0:* LISTEN - tcp 0 0 0.0.0.0:8084 0.0.0.0:* LISTEN - tcp 0 0 127.0.0.1:3306 0.0.0.0:* LISTEN - tcp 0 0 127.0.0.1:37887 0.0.0.0:* LISTEN - tcp 0 0 0.0.0.0:22 0.0.0.0:* LISTEN - tcp 0 0 0.0.0.0:80 0.0.0.0:* LISTEN - tcp 0 0 127.0.0.1:8200 0.0.0.0:* LISTEN - tcp6 0 0 :::22 :::* LISTEN - tcp6 0 0 :::80 :::* LISTEN -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
