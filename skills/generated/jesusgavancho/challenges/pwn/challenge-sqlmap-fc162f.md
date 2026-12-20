---
id: challenge-sqlmap-fc162f
name: SQLMAP
description: Introduction In this room, we will learn about sqlmap and how it can be used to exploit SQL Injection vulnerabilities. What is sqlmap? sqlmap is an open source penetration testing tool developed by Bernardo Damele Assumpcao Guimaraes and Miroslav Stampar that automates the process of detecting and exploiting SQL injection flaws and taking over database servers. It comes with a powerful detection engine, many niche features for the ultimate penetration tester, and a broad range of switches lasting from database fingerprinting, fetching data from the database, to accessing the underlying file sy
category: pwn
triggers: [sqlmap, buffer_overflow, unknown]
tools: [nmap, gobuster, burpsuite, sqlmap, wget, python, strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-60065b8a2322
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQLMAP

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-60065b8a2322.json` (`TECH-D443FCAA3513DF61`)
**Source validation:** `imported`

## When to use

- SQLMAP
- buffer_overflow
- Unknown

## Steps

### 1. To show the basic help menu, simply type `sqlmap -h` in the terminal.

Help Message

**Expected:** nare@nare$ sqlmap -h ___ __H__ ___ ___[']_____ ___ ___ {1.6#stable} |_ -| . [(] | .'| . | |___|_ [']_|_|_|__,| _| |_|V... |_| https://sqlmap.org Usage: python3 sqlmap [options] Options: -h, --help Show basic help message and exit -hh Show advanced help message and exit --version Show program's version number and exit -v VERBOSE Verbosity level: 0-6 (default 1) Target: At least one of these options has to be provided to define the target(s) -u URL, --url=URL Target URL (e.g. "http://www.site.com/

### 2. SQLMap Challenge

Start Machine Deploy the machine attached to this task, then navigate to MACHINE_IP _(this machine can take up to 3 minutes to boot)_ Task: We have deployed an application to collect 'Blood Donations'. The request seems to be vulnerable. Exploit a SQL Injection vulnerability on the vulnerable application to find the flag. Answer the questions below What is the name of the interesting directory ? use gobuster blood* Who is the current db user? root* What is the final flag? <REDACTED_FLAG>* [[

**Expected:** ┌──(kali㉿kali)-[~] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- Nmap? More like slowmap.🐢 [~] The

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
