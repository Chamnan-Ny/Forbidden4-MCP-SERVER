---
id: challenge-net-sec-challenge-1c1570
name: Net Sec Challenge
description: Congratulations. In this module, we have learned about passive reconnaissance, active reconnaissance, Nmap, protocols and services, and attacking logins with Hydra. Time to continue your journey with a new module. *No answer needed* [[Protocols and Servers 2]]
category: crypto
triggers: [net sec challenge, rsa, unknown, net, sec, challenge]
tools: [nmap, strings, file, hydra]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-f774736459d8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Net Sec Challenge

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-f774736459d8.json` (`TECH-B6F985467B86E3D2`)
**Source validation:** `imported`

## When to use

- Net Sec Challenge
- rsa
- Unknown

## Steps

### 1. Challenge Questions

You can answer the following questions using Nmap, Telnet, and Hydra. What is the highest port number being open less than 10,000? 8080* There is an open port outside the common 1000 ports; it is above 10,000. What is it? 10021* How many TCP ports are open? 6* What is the flag hidden in the HTTP server header? <REDACTED_FLAG>* What is the flag hidden in the SSH server header? <REDACTED_FLAG>* We have an FTP server listening on a nonstandard port. What is the version of the FTP server? *v Documented artifact: ┌──(kali㉿kali)-[~] └─$ ftp {target_ip} 10021 Connected to {target_ip}. 220 (vsFTPd 3.0.3) Name ({target_ip}:kali): eddie 331 Please specify the password. Password: 230 Login successful. Remote system type is UNIX. Using binary mode to transfer files. ftp> ls 229 Entering Extended Passive Mode (|||30110|) 150 Here comes the directory listing. 226 Directory send OK. ftp> quit 221 Goodbye. ┌──(kali㉿kali)-[~] └─$ ftp {target_ip} 10021 Connected to {target_ip}. 220 (vsFTPd 3.0.3) Name (

**Expected:** ┌──(kali㉿kali)-[~] └─$ rustscan -a {target_ip} --ulimit 5000 -b 65535 -- -A .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- 😵 https://admin.tryhackme.com [~] The

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
