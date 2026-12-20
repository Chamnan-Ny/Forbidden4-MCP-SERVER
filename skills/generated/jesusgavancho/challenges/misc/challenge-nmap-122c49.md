---
id: challenge-nmap-122c49
name: Nmap (b23043)
description: The main point is to examine our use and enumeration of Zabbit interfaces. I think reading documents is the most time-consuming thing. The SQL injection part is not complicated. For root, it is very interesting to use a shell packaging script here, which just corresponds to the name of the machine reset, which is very interesting.
category: misc
triggers: [nmap, general, ctf 11]
tools: [nmap, burpsuite, sqlmap, curl, netcat, python, file, openssl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-23a94d60c707
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Nmap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-23a94d60c707.json` (`TECH-49BFFFCC630F1C47`)
**Source validation:** `imported`

## When to use

- Nmap
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/Unrested] └─$ nmap -sC -sV -Pn {target_ip} -oN ./nmap.txt Starting Nmap 7.95 ( https://nmap.org ) at 2025-07-24 16:50 UTC Nmap scan report for {target_ip} Host is up (0.40s latency). Not shown: 998 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 3e:ea:45:4b:c5:d1:6d:6f:e2:d4:d1:3b:0a:3d:a9:4f (ECDSA) |_ 256 64:cc:75:de:4a:e6:a5:b4:73:eb:3f:1b:cf:b4:e3

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Machine Information As is common in real life pentests, you will start the Unrested box with credentials for the following account on Zabbix: matthew / 96qzn0h2e1k3

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/Unrested] └─$ python3 exploit.py -u matthew -p 96qzn0h2e1k3 -t http://{target_ip}/zabbix [!] VULNERABLE.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
curl -x http://127.0.0.1:8080 http://{target_ip}/zabbix/api_jsonrpc.php \
  -H 'Content-Type: application/json-rpc' \
  -d '{"jsonrpc": "2.0", "method": "user.login", "params": {"username": "matthew", "password": "96qzn0h2e1k3"}, "id": 1}'
```

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: $db_roles = DBselect( 'SELECT u.userid'.($options['selectRole'] ? ',r.'.implode(',r.', $options['selectRole']) : ''). ' FROM users u,role r'. ' WHERE u.roleid=r.roleid'. ' AND '.dbConditionInt('u.userid', $userIds) );

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: SELECT u.userid,r.role1,r.role2 FROM users u, role r WHERE u.roleid=role.roleid AND u.userid in [$userIds];

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
