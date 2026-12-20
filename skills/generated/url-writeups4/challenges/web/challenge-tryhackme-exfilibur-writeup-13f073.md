---
id: challenge-tryhackme-exfilibur-writeup-13f073
name: TryHackMe: Exfilibur — Writeup
description: > Source: https://newbiex.medium.com/tryhackme-exfilibur-writeup-fbe25837c525 [Ctf Writeup](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/ctf-writeup?source%3Dpost_page---header_tags--fbe25837c525------------------------------------------) [Tryhackme](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/tryhackme?source%3Dpost_page---header_tags--fbe25837c525------------------------------------------) [Ethical Hacking](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/ethical-hacking?source%3Dpost_
category: web
triggers: [tryhackme exfilibur writeup, web, tryhackme, exfilibur, writeup]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-3a70dc12e914
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: Exfilibur — Writeup

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-3a70dc12e914.json` (`TECH-237A9683C83DCBE2`)
**Source validation:** `imported`

## When to use

- TryHackMe: Exfilibur — Writeup
- web

## Steps

### 1. Nmap

nmap -sC -sV -A T4 -oN nmap -v 10.10.235.218 Press enter or click to view image in full size Nmap Result The result of Gobuster shows the directory of the /blog endpoint gobuster dir -u http://10.10.235.218/ -w /usr/share/wordlists/dirbuster/directory-2.3-medium.txt -t 100 Press enter or click to view image in full size can use any dirsearch to brute-force content When I visited “10.10.235.218/blog”, I found a /blog/ introduction page. Press enter or click to view image in full size Checking the view page source of “10.10.235.218/blog” then, I saw the BlogEngine.NET 3.3.7.0 Press enter or click to view image in full size I’ve searched BlogEngine.NET 3.3.7.0, which has an exploit. [CVE-2019–1

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
