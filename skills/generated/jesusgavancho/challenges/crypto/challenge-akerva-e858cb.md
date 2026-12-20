---
id: challenge-akerva-e858cb
name: Akerva
description: Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.html [+] The external WP-Cron seems to be enabled: http://{target_ip}/wp-cron.php [+] WordPress vers
category: crypto
triggers: [akerva, rsa, ctf 11]
tools: [nmap, ffuf, curl, wget, python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-7bcb67205faf
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Akerva

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-7bcb67205faf.json` (`TECH-941BD0B0AE7B2FBA`)
**Source validation:** `imported`

## When to use

- Akerva
- rsa
- CTF 11

## Steps

### 1. First of all

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction ... ## Plain Sight ... ## Take a Look Around 在 udp 扫描结果中发现了 snmp 服务，进行探测 ... 尝试更换其他协议进行请求，比如 `POST`

### 2. First of all (command 2)

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction ... ## Plain Sight ... ## Take a Look Around 在 udp 扫描结果中发现了 snmp 服务，进行探测 ... 尝试更换其他协议进行请求，比如 `POST`

### 3. First of all (command 3)

Open {target_ip}:22 Open {target_ip}:80 Open {target_ip}:5000 161/udp open snmp SNMPv1 server; net-snmp SNMPv3 server (public) 22/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) 5000/tcp open http Werkzeug httpd 0.16.0 (Python 2.7.15+) [+] Started: Wed Mar 6 23:25:10 2024 Interesting Finding(s): [+] Headers [+] XML-RPC seems to be enabled: http://{target_ip}/xmlrpc.php [+] WordPress readme found: http://{target_ip}/readme.

**Expected:** ## Introduction ... ## Plain Sight ... ## Take a Look Around 在 udp 扫描结果中发现了 snmp 服务，进行探测 ... 尝试更换其他协议进行请求，比如 `POST`

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
