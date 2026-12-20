---
id: challenge-daily-bugle-ba3dc0
name: Daily Bugle
description: Access the web server, who robbed the bank? spiderman*
category: web
triggers: [daily bugle, sql_injection, unknown, daily, bugle]
tools: [nmap, sqlmap, netcat, python, file, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-608752102bd1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Daily Bugle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-608752102bd1.json` (`TECH-2EA67C8396781AE8`)
**Source validation:** `imported`

## When to use

- Daily Bugle
- sql_injection
- Unknown

## Steps

### 1. Deploy

Access the web server, who robbed the bank? spiderman*

**Expected:** ┌──(kali㉿kali)-[~/skynet] └─$ sudo nmap -sC -sV -T4 -A -Pn -sS -n -O {target_ip} [sudo] password for kali: Starting Nmap 7.92 ( https://nmap.org ) at 2022-09-27 20:50 EDT Nmap scan report for {target_ip} Host is up (0.19s latency). Not shown: 997 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.4 (protocol 2.0) | ssh-hostkey: | 2048 68:ed:7b:19:7f:ed:14:e6:18:98:6d:c5:88:30:aa:e9 (RSA) | 256 5c:d6:82:da:b2:19:e3:37:99:fb:96:82:08:70:ee:9d (ECDSA) |_ 256 d2:a9:75:cf:2

### 2. Obtain user and root

What is the Joomla version? I wonder if this version of Joomla is vulnerable... 3.7.0* Instead of using SQLMap, why not use a python script!* What is Jonah's cracked password? SQLi & JohnTheRipper spiderman123* Now click on index.php and replace the content with the code from the PHP reverse shell you have downloaded (remember to put your IP address and port). Then click on Save. What is the user flag? <REDACTED_HASH>* What is the root flag? https://gtfobins.github.io/ eec3d5329

**Expected:** http://{target_ip}/administrator/manifests/files/joomla.xml 3.7.0 or http://{target_ip}/README.txt 1- What is this? * This is a Joomla! installation/upgrade package to version 3.x * Joomla! Official site: https://www.joomla.org * Joomla! 3.7 version history - https://docs.joomla.org/Joomla_3.7_version_history * Detailed changes in the Changelog: https://github.com/joomla/joomla-cms/commits/master 2- What is Joomla? * Joomla! is a Content Management System (CMS) which enables you to build Web sit

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
