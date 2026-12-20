---
id: challenge-emilie-c21286
name: Emilie
description: Public ctf 11 write-up for Emilie.
category: crypto
triggers: [emilie, rsa, ctf 11]
tools: [nmap]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-d177f72f012b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Emilie

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-d177f72f012b.json` (`TECH-8D30C13D7FAFFB07`)
**Source validation:** `imported`

## When to use

- Emilie
- rsa
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
Nmap scan report for bogon ({target_ip})
Host is up (0.25s latency).
Not shown: 65529 closed tcp ports (reset)
PORT      STATE SERVICE     VERSION
22/tcp    open  ssh         OpenSSH 8.2p1 Ubuntu 4 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   3072 8b:8c:dd:5a:5d:97:ce:fc:a4:b9:0a:9d:d6:43:7a:78 (RSA)
|   256 a6:0e:b9:34:ea:e4:0d:82:0a:22:4b:68:4a:c7:12:c2 (ECDSA)
|_  256 d4:6a:55:a3:68:14:8c:67:6e:3d:6b:7e:31:69:c9:f4 (ED25519)
80/tcp    open  http        Apache httpd 2.4.41 ((Ubuntu))
|_http-title: Apache2 Ubuntu Default Page: It works
|_http-server-header: Apache/2.4.41 (Ubuntu)
| http-methods:
|_  Supported Methods: POST OPTIONS HEAD GET
139/tcp   open  netbios-ssn Samba smbd 4
445/tcp   open  netbios-ssn Samba smbd 4
3306/tcp  open  mysql?
| mysql-info:
|   Protocol: 10
|   Version: 8.0.20-0ubuntu0.20.04.1
|   Thread ID: 65
|   Capabilities flags: 65535
|   Some Capabilities: DontAllowDatabaseTableColumn, ConnectWithDatabase, SupportsTransactions, IgnoreSpaceBeforeParenthesis, Support41Auth, FoundRows, ODBCClient, Speaks41ProtocolOld, IgnoreSigpipes, SwitchToSSLAfterHandshake, SupportsLoadDataLocal, LongColumnFlag, LongPassword, InteractiveClient, Speaks41ProtocolNew, SupportsCompression, SupportsMultipleResults, SupportsAuthPlugins, SupportsMultipleStatments
|   Status: Autocommit
|   Salt: M%@NsKM\x1D)oDAZ>Q5OcU,
|_  Auth Plugin Name: caching_sha2_password
33060/tcp open  mysqlx?
Device type: general purpose
Running: Linux 4.X|5.X
OS CPE: cpe:/o:linux:linux_kernel:4 cpe:/o:linux:linux_kernel:5
OS details: Linux 4.15 - 5.19
Uptime guess: 21.495 days (since Fri Mar 21 07:50:46 2025)
Network Distance: 2 hops
TCP Sequence Prediction: Difficulty=260 (Good luck!)
IP ID Sequence Generation: All zeros
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(randark ㉿ kali)-[~] └─$ sudo wpscan --url {target_ip} _______________________________________________________________ __ _______ _____ \ \ / / __ \ / ____| \ \ /\ / /| |__) | (___ ___ __ _ _ __ ® \ \/ \/ / | ___/ \___ \ / __|/ _` | '_ \ \ /\ / | | ____) | (__| (_| | | | | \/ \/ |_| |_____/ \___|\__,_|_| |_| WordPress Security Scanner by the WPScan Team Version 3.8.28 Sponsored by Automattic - https://automattic.com/ @_WPScan_, @ethicalhack3r, @erwan_lr, @firefart ____________________________

## Placeholders to review

`PORT`, `STATE`, `SERVICE`, `VERSION`, `ED25519`, `POST`, `OPTIONS`, `HEAD`, `GET`, `CPE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
