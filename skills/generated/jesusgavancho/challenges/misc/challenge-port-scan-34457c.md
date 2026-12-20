---
id: challenge-port-scan-34457c
name: Port scan
description: This is a very simple machine, and each step is easy to see and think of. There is even a direct exploit script to get a shell in one click. This is a very simple machine, and each step is easy to see and think of. There is even a direct exploit script to get a shell in one click.
category: misc
triggers: [port scan, networking, ctf 11, port, scan]
tools: [nmap, ffuf, dirb, curl, netcat, python, file, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-e76dc8b235b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Port scan

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-e76dc8b235b6.json` (`TECH-5B926B813787043D`)
**Source validation:** `imported`

## When to use

- Port scan
- networking
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sC -sV -Pn {target_ip} -oN ./nmap.txt

PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 9.6p1 Ubuntu 3ubuntu13.11 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   256 62:ff:f6:d4:57:88:05:ad:f4:d3:de:5b:9b:f8:50:f1 (ECDSA)
|_  256 4c:ce:7d:5c:fb:2d:a0:9e:9f:bd:f5:5c:5e:61:50:8a (ED25519)
80/tcp open  http    nginx 1.24.0 (Ubuntu)
|_http-server-header: nginx/1.24.0 (Ubuntu)
|_http-title: Edukate - Online Education Website
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
ffuf -u http://planning.htb/FUZZ -w /usr/share/wordlists/dirb/common.txt

                        [Status: 200, Size: 23914, Words: 8236, Lines: 421, Duration: 373ms]
css                     [Status: 301, Size: 178, Words: 6, Lines: 8, Duration: 358ms]
img                     [Status: 301, Size: 178, Words: 6, Lines: 8, Duration: 343ms]
index.php               [Status: 200, Size: 23914, Words: 8236, Lines: 421, Duration: 452ms]
js                      [Status: 301, Size: 178, Words: 6, Lines: 8, Duration: 342ms]
lib                     [Status: 301, Size: 178, Words: 6, Lines: 8, Duration: 359ms]
:: Progress: [4614/4614] :: Job [1/1] :: 82 req/sec :: Duration: [0:00:54] :: Errors: 0 ::
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
ffuf -u http://planning.htb/ -w /usr/share/wordlists/seclists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host:FUZZ.planning.htb" -fs 178

grafana                 [Status: 302, Size: 29, Words: 2, Lines: 3, Duration: 98ms]
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Machine Information As is common in real life pentests, you will start the Planning box with credentials for the following account: admin / 0D5oT70Fq13EvB5r

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: https://github.com/z3k0sec/CVE-2024-9264-RCE-Exploit CVE-2024-9264-RCE-Exploit in Grafana via SQL Expressions https://github.com/nollium/CVE-2024-9264 Grafana Post-Auth DuckDB SQL Injection (RCE, File Read)

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/Planning/CVE-2024-9264-RCE-Exploit] └─$ python3 poc.py -h usage: poc.py [-h] --url URL --username USERNAME --password PASSWORD --reverse-ip REVERSE_IP --reverse-port REVERSE_PORT Authenticate to Grafana and create a reverse shell payload options: -h, --help show this help message and exit --url URL Grafana URL (e.g., http://127.0.0.1:3000) --username USERNAME Grafana username --password PASSWORD Grafana password --reverse-ip REVERSE_IP Reverse shell IP

## Placeholders to review

`PORT`, `STATE`, `SERVICE`, `VERSION`, `ED25519`, `FUZZ`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
