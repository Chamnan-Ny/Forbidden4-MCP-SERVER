---
id: challenge-imported-html-e988d8
name: Imported HTML
description: 1- What port has a webpage frank was able to stand up? 2- What did frank leave exposed on the site? 3- user flag 4- root flag Enumeration:
category: crypto
triggers: [imported html, rsa, unknown, imported, html]
tools: [nmap, strings, file, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: psechopath-tryhackme-writeup-f7bcc56fd41b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `psechopath-tryhackme-writeup-f7bcc56fd41b.json` (`TECH-B2C58130EC0FA072`)
**Source validation:** `imported`

## When to use

- Imported HTML
- rsa
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:**   ~/THM/frank with root@ubuntu ❯ rustscan {target_ip} .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' Faster Nmap scanning with Rust. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- 😵 https://admin.tryhackme.com [~] The config file is e

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:**   ~/THM/frank took  1m 17s with root@ubuntu ❯ nmap -sV -sC -Pn -n -A -p 22,3000,10255,10259,10257,10250,16443,25000,31337,32000 {target_ip} Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times will be slower. Starting Nmap 7.91 ( https://nmap.org ) at 2021-11-03 18:12 CET Stats: 0:01:12 elapsed; 0 hosts completed (1 up), 1 undergoing Service Scan Service scan Timing: About 70.00% done; ETC: 18:14 (0:00:30 remaining) Nmap scan report for {target_ip} Host is up (0.31s

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
