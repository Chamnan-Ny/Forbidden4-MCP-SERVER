# The Card

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47451860C4E5B66D`
> Repository: CleanCoderK/Holmes_CTF_2025_HTB
> Original path: 01_The_Card.md
> Source: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/01_The_Card.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Holmes CTF 2025 HTB
**Difficulty:** 

## Description

Q01) Analyze the provided logs and identify what is the first User-Agent used by the attacker against Nicole Vale's honeypot. (string) We have three log files. Let's check the access.log first. So the first User-Agent is "Lilnunc/4A4D - SpecterEye".

## Concept

Q01) Analyze the provided logs and identify what is the first User-Agent used by the attacker against Nicole Vale's honeypot. (string) We have three log files. Let's check the access.log first. So the first User-Agent is "Lilnunc/4A4D - SpecterEye".

## Objective

Reproduce the documented solution for The Card and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q01
- Q02
- Q02 (command 2)
- Q02 (command 3)

## Tools

file, docker

## Phases

### analysis: Q01

Q01) Analyze the provided logs and identify what is the first User-Agent used by the attacker against Nicole Vale's honeypot. (string) We have three log files. Let's check the access.log first. So the first User-Agent is "Lilnunc/4A4D - SpecterEye".

```bash
➜  cat access.log | head
2025-05-01 08:23:12 {target_ip} - - [01/May/2025:08:23:12 +0000] "GET /robots.txt HTTP/1.1" 200 847 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:23:45 {target_ip} - - [01/May/2025:08:23:45 +0000] "GET /sitemap.xml HTTP/1.1" 200 2341 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:24:12 {target_ip} - - [01/May/2025:08:24:12 +0000] "GET /.well-known/security.txt HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:24:23 {target_ip} - - [01/May/2025:08:24:23 +0000] "GET /admin HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:24:34 {target_ip} - - [01/May/2025:08:24:34 +0000] "GET /login HTTP/1.1" 200 4521 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:25:01 {target_ip} - - [01/May/2025:08:25:01 +0000] "GET /wp-admin HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:25:12 {target_ip} - - [01/May/2025:08:25:12 +0000] "GET /phpmyadmin HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:25:23 {target_ip} - - [01/May/2025:08:25:23 +0000] "GET /database HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-01 08:25:34 {target_ip} - - [01/May/2025:08:25:34 +0000] "GET /backup HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
2025-05-03 14:12:43 {target_ip} - - [03/May/2025:14:12:43 +0000] "GET /api/v1/users HTTP/1.1" 200 1024 "-" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
```

### analysis: Q02

Q02) It appears the threat actor deployed a web shell after bypassing the WAF. What is the file name? (filename.ext) First check the any possible web shell in waf.log file. Then confirm the web shell utility in access.log and application.log. waf.log access.log application.log

```bash
➜  cat waf.log| grep -i shell
2025-05-15 11:25:01 [CRITICAL] waf.exec - IP {target_ip} - Rule: WEBSHELL_DEPLOYMENT - Action: BYPASS - Web shell creation detected
2025-05-15 11:25:12 [CRITICAL] waf.exec - IP {target_ip} - Rule: WEBSHELL_DEPLOYMENT - Action: BYPASS - PHP web shell temp_4A4D.php created
2025-05-18 15:02:12 [CRITICAL] waf.exec - IP {target_ip} - Rule: WEBSHELL_EXECUTION - Action: BYPASS - Web shell access via temp_4A4D.php
2025-05-18 15:02:23 [CRITICAL] waf.exec - IP {target_ip} - Rule: WEBSHELL_EXECUTION - Action: BYPASS - Command execution through web shell
2025-05-18 15:02:34 [CRITICAL] waf.exec - IP {target_ip} - Rule: DATA_STAGING - Action: BYPASS - Data staging via web shell
2025-05-19 10:12:45 [CRITICAL] waf.exec - IP {target_ip} - Rule: REVERSE_SHELL - Action: BYPASS - Reverse shell listener deployment
```

### analysis: Q02 (command 2)

Q02) It appears the threat actor deployed a web shell after bypassing the WAF. What is the file name? (filename.ext) First check the any possible web shell in waf.log file. Then confirm the web shell utility in access.log and application.log. waf.log access.log application.log

```bash
➜  cat access.log| grep -i 'temp_4A4D'
2025-05-18 15:02:12 {target_ip} - - [18/May/2025:15:02:12 +0000] "GET /uploads/temp_4A4D.php?cmd=ls%20-la%20/var/www/html/uploads/ HTTP/1.1" 200 2048 "-" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
2025-05-18 15:02:23 {target_ip} - - [18/May/2025:15:02:23 +0000] "GET /uploads/temp_4A4D.php?cmd=whoami HTTP/1.1" 200 256 "-" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
2025-05-18 15:02:34 {target_ip} - - [18/May/2025:15:02:34 +0000] "GET /uploads/temp_4A4D.php?cmd=tar%20-czf%20/tmp/exfil_4A4D.tar.gz%20/var/www/html/config/%20/var/log/webapp/ HTTP/1.1" 200 128 "-" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
```

### analysis: Q02 (command 3)

Q02) It appears the threat actor deployed a web shell after bypassing the WAF. What is the file name? (filename.ext) First check the any possible web shell in waf.log file. Then confirm the web shell utility in access.log and application.log. waf.log access.log application.log

Documented artifact:
➜  cat application.log| grep -i 'temp_4A4D'
2025-05-15 11:25:01 [CRITICAL] webapp.api.v2.debug - Backdoor deployment initiated by {target_ip} - command: 'echo "" > /var/www/html/uploads/temp_4A4D.php'
2025-05-15 11:25:12 [CRITICAL] webapp.api.v2.debug - Web shell created at /uploads/temp_4A4D.php by {target_ip}
2025-05-18 15:02:12 [CRITICAL] webapp.security - Web shell access detected - temp_4A4D.php executed by {target_ip}

### analysis: Q03

Q03) The threat actor also managed to exfiltrate some data. What is the name of the database that was exfiltrated? (filename.ext) Make grep search and found out the database name in three log files.

```bash
➜  grep -ir database
./cogwork-intel-graph-1758546712870.json:      "description": "An advanced persistent threat targeting CogWork-1 Quantum Research Institute's temporal mechanics experiments, stealing classified research on dimensional physics. The attack manipulated quantum computing arrays and corrupted temporal calculation databases.",
./access.log:2025-05-01 08:25:23 {target_ip} - - [01/May/2025:08:25:23 +0000] "GET /database HTTP/1.1" 404 162 "-" "Lilnunc/4A4D - SpecterEye"
./access.log:2025-05-18 14:58:23 {target_ip} - - [18/May/2025:15:58:23 +0000] "GET /uploads/database_dump_4A4D.sql HTTP/1.1" 200 52428800 "-" "4A4D RetrieveR/1.0.0"
./application.log:2025-05-18 14:58:23 [CRITICAL] webapp.security - Database dump accessed - database_dump_4A4D.sql downloaded by {target_ip}
./application.log:2025-05-19 07:16:01 [CRITICAL] webapp.security - Database direct access via tunnel - MySQL connection from {target_ip}
./waf.log:2025-05-18 14:58:23 [CRITICAL] waf.exec - IP {target_ip} - Rule: DATABASE_DOWNLOAD - Action: BYPASS - Database file download: database_dump_4A4D.sql
./waf.log:2025-05-19 07:16:01 [CRITICAL] waf.exec - IP {target_ip} - Rule: DATABASE_TUNNEL - Action: BYPASS - Database access via SSH tunnel
```

## Source

- Repository: `CleanCoderK/Holmes_CTF_2025_HTB`
- Path: `01_The_Card.md`
- Commit: `f8d8b623a8196e71e60ec1bce02cc42c59877a94`
- URL: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/01_The_Card.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
